"""SDK-free regression tests for the actual registration functions."""
import ast
from pathlib import Path
from types import SimpleNamespace
import unittest


class Event:
    def __init__(self):
        self.callbacks = []
        self.fail_add = False
        self.fail_remove = False

    def Add(self, callback):
        if self.fail_add:
            raise RuntimeError("add failed")
        self.callbacks.append(callback)

    def Remove(self, callback):
        if self.fail_remove:
            raise RuntimeError("remove failed")
        self.callbacks.remove(callback)


class LifecycleTests(unittest.TestCase):
    def setUp(self):
        self.events = [Event() for _ in range(4)]
        system = SimpleNamespace(Scene=SimpleNamespace(OnChange=self.events[0], OnTakeChange=self.events[1]),
                                 OnConnectionDataNotify=self.events[2])
        app = SimpleNamespace(OnFileExit=self.events[3])
        self.scope = {"FBSystem": lambda: system, "FBApplication": lambda: app,
                      "_CALLBACKS_INSTALLED": False, "_RUNTIME_WATCHERS": []}
        for name in ("_on_scene_change", "_on_take_change", "_on_connection_data_notify", "_on_file_exit"):
            self.scope[name] = lambda: None
        source = Path(__file__).resolve().parents[1] / "aminate_mobu.py"
        tree = ast.parse(source.read_text(encoding="utf-8"))
        functions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and
                     node.name in ("install_runtime_watchers", "remove_runtime_watchers")]
        exec(compile(ast.Module(body=functions, type_ignores=[]), str(source), "exec"), self.scope)

    def test_repeated_install_remove_and_replaced_globals(self):
        for _ in range(25):
            self.scope["install_runtime_watchers"]()
            self.scope["install_runtime_watchers"]()
            self.assertEqual([len(event.callbacks) for event in self.events], [1, 1, 1, 1])
            # Removing by the current global function would leak the old identity.
            self.scope["_on_scene_change"] = lambda: None
            self.scope["remove_runtime_watchers"]()
            self.scope["remove_runtime_watchers"]()
            self.assertFalse(any(event.callbacks for event in self.events))

    def test_partial_install_rolls_back(self):
        self.events[2].fail_add = True
        with self.assertRaisesRegex(RuntimeError, "add failed"):
            self.scope["install_runtime_watchers"]()
        self.assertFalse(any(event.callbacks for event in self.events))
        self.assertFalse(self.scope["_CALLBACKS_INSTALLED"])

    def test_failed_detach_retains_identity_for_retry(self):
        self.scope["install_runtime_watchers"]()
        self.events[0].fail_remove = True
        with self.assertRaisesRegex(RuntimeError, "Could not detach 1"):
            self.scope["remove_runtime_watchers"]()
        self.assertEqual(len(self.scope["_RUNTIME_WATCHERS"]), 1)
        self.assertTrue(self.scope["_CALLBACKS_INSTALLED"])
        self.events[0].fail_remove = False
        self.scope["remove_runtime_watchers"]()
        self.assertFalse(self.scope["_RUNTIME_WATCHERS"])


if __name__ == "__main__":
    unittest.main()
