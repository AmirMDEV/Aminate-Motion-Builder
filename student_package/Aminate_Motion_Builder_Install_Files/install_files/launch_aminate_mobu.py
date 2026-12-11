from __future__ import absolute_import, division, print_function

import os
import sys


MODULE_ROOT = os.path.dirname(os.path.abspath(__file__))


def launch():
    while MODULE_ROOT in sys.path:
        sys.path.remove(MODULE_ROOT)
    sys.path.insert(0, MODULE_ROOT)
    import aminate_mobu

    return aminate_mobu.launch_aminate_mobu()


def reload_runtime():
    """Developer-only reload after all old callbacks and Qt owners are gone.

    Run from the host Python editor/bridge, never from an Aminate signal slot.
    Ordinary launch and installation deliberately do not hot reload.
    """
    import importlib
    import aminate_mobu as runtime

    if runtime.QtCore is None or runtime._qt_application() is None:
        raise RuntimeError("A live MotionBuilder Qt application is required.")
    if runtime.QtCore.QThread.currentThread() != runtime._qt_application().thread():
        raise RuntimeError("Reload must run on the MotionBuilder UI thread.")
    if not hasattr(runtime, "shutdown_runtime"):
        raise RuntimeError("Restart MotionBuilder once to adopt lifecycle-safe reload support.")
    runtime.shutdown_runtime(drain_events=True)
    runtime = importlib.reload(runtime)
    runtime.launch_aminate_mobu()
    return runtime


if __name__ == "__main__":
    launch()
