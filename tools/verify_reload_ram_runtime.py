"""Run inside an existing MotionBuilder UI thread; never launches the host."""
from __future__ import annotations

import ctypes
from ctypes import wintypes
import gc
import hashlib
import json
import os
from pathlib import Path
import weakref


def _memory():
    class Counters(ctypes.Structure):
        _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [
            (name, ctypes.c_size_t) for name in (
                "PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage",
                "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage",
                "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage", "PrivateUsage",
            )
        ]
    counters = Counters()
    counters.cb = ctypes.sizeof(counters)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    psapi = ctypes.WinDLL("psapi", use_last_error=True)
    kernel.GetCurrentProcess.restype = wintypes.HANDLE
    psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
    if not psapi.GetProcessMemoryInfo(kernel.GetCurrentProcess(), ctypes.byref(counters), counters.cb):
        raise ctypes.WinError(ctypes.get_last_error())
    return {"private_bytes": counters.PrivateUsage, "working_set_bytes": counters.WorkingSetSize}


def run(cycles=20, warmup=3, max_growth_mb=32, max_slope_mb=1, report_path=None):
    import aminate_mobu as runtime
    import launch_aminate_mobu as launcher

    if cycles < 5 or warmup < 1:
        raise ValueError("Require at least five measured cycles and one warmup cycle.")
    app = runtime._qt_application()
    if app is None:
        raise RuntimeError("MotionBuilder Qt host is unavailable.")
    if getattr(runtime, "RUNTIME_LIFECYCLE_VERSION", 0) != 1:
        raise RuntimeError("Restart MotionBuilder to adopt lifecycle version 1 before testing.")
    samples = []
    retired_callbacks = []
    failures = []
    for index in range(warmup + cycles + 1):
        retired_callbacks.extend(weakref.ref(callback) for _, callback in runtime._RUNTIME_WATCHERS)
        runtime = launcher.reload_runtime()
        runtime.install_runtime_watchers()  # idempotence must not multiply registrations
        runtime.QtCore.QCoreApplication.sendPostedEvents(None, runtime.QtCore.QEvent.DeferredDelete)
        app.processEvents()
        gc.collect()
        if len(runtime._RUNTIME_WATCHERS) not in (3, 4):
            failures.append("Unexpected callback count in cycle {0}".format(index))
        if any(ref() is not None for ref in retired_callbacks):
            failures.append("Retired callback retained in cycle {0}".format(index))
        if len(runtime._existing_aminate_mobu_docks()) != 1:
            failures.append("Duplicate or missing dock in cycle {0}".format(index))
        if len(runtime._existing_aminate_launcher_toolbars()) != 1:
            failures.append("Duplicate or missing toolbar in cycle {0}".format(index))
        if index >= warmup:
            sample = _memory()
            sample["cycle"] = index - warmup
            samples.append(sample)
    values = [sample["private_bytes"] for sample in samples]
    growth = values[-1] - values[0]
    center = (len(values) - 1) / 2.0
    slope = sum((i - center) * value for i, value in enumerate(values)) / sum(
        (i - center) ** 2 for i in range(len(values))
    )
    if growth > max_growth_mb * 1024 ** 2:
        failures.append("Private RAM growth exceeded budget")
    if slope > max_slope_mb * 1024 ** 2:
        failures.append("Private RAM slope exceeded budget")
    # Exercise the same complete cleanup as host exit, twice, then leave usable UI.
    runtime.shutdown_runtime(drain_events=True)
    runtime.shutdown_runtime(drain_events=True)
    if runtime._RUNTIME_WATCHERS or runtime._QT_TOOLTIP_FILTER is not None:
        failures.append("Shutdown retained owned callbacks or filter")
    runtime.launch_aminate_mobu()
    payload = {
        "ok": not failures, "pid": os.getpid(), "source": str(Path(runtime.__file__).resolve()),
        "source_sha256": hashlib.sha256(Path(runtime.__file__).read_bytes()).hexdigest(),
        "lifecycle_version": runtime.RUNTIME_LIFECYCLE_VERSION,
        "cycles": cycles, "warmup": warmup, "samples": samples,
        "private_growth_bytes": growth, "private_slope_bytes_per_cycle": slope,
        "max_growth_mb": max_growth_mb, "max_slope_mb": max_slope_mb,
        "failures": failures,
    }
    if report_path:
        Path(report_path).write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("AMINATE_RELOAD_RAM_RUNTIME " + json.dumps(payload, sort_keys=True))
    if failures:
        raise RuntimeError("Aminate reload/RAM regression: " + "; ".join(failures))
    return payload


if __name__ == "__main__":
    run()
