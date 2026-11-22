# PerfectIO — Phase 2 kernel walking skeleton

This is an intentionally small, pure-Python Phase 2 draft based on Architecture Specification v0.2, CEP-001 v0.3, CEP-002 v0.3 and CEP-003 v0.6.1.

It demonstrates an independent kernel advancing native Python coroutines, an independent FIFO scheduler, task lifecycle transitions, per-task `contextvars.Context`, a single `checkpoint` trap, batched `run_until_idle()`, a minimal native `run()` loop, and loud rejection of unsupported yields. It does not use `asyncio.Task` to execute PerfectIO tasks.

## Quick start

```python
from perfectio import checkpoint, run

async def main():
    print("before")
    await checkpoint()
    print("after")
    return 42

assert run(main()) == 42
```

## Status and deliberate exclusions

This is a Phase 2 walking skeleton, not a usable structured-concurrency release. It intentionally does not implement task groups, waits/reschedule, abort registrations, timers, cancellation delivery, sleep, I/O, inbox/thread wakeups, hosted modes, uvloop integration, instruments, or shutdown cancellation. Those belong to later phases in CEP-003 §24. The internal `_spawn` exists to test kernel scheduling; it is not a public task-spawning API and does not yet provide CEP-001 ownership guarantees.

The benchmark is a smoke baseline only. Its workloads are not semantically equivalent and must not be used to claim a performance advantage. Run it on Python 3.14/3.15 after installing the project; this environment's test run may use an older interpreter and is not a target-version certification.
