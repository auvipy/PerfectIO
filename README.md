# PerfectIO — CEP-001 / CEP-002 implementation draft

This is an initial, deliberately layered implementation draft based on:

- CEP-001 v0.3 — Task Model and Structured Concurrency Semantics
- CEP-002 v0.3 — Cancellation, Deadlines and Exception Propagation
- CEP-003 v0.6.1 — Independent Runtime, Kernel, Scheduler and I/O Architecture

## Scope of this draft

This draft establishes the foundational data model and cancellation-scope contract:

- Public `TaskState` and immutable `TaskInfo`.
- Internal slotted task-control-block representation.
- Task outcome classification.
- FIFO ready-queue contract implementation.
- Runtime/task context variables.
- `Cancelled`, `Abort`, cancellation-scope nesting and attribution.
- Monotonic clock and deadline primitives.
- Focused unit tests for these foundations.

It is **not yet a complete runnable concurrency runtime**. In particular, it does not claim to implement the kernel's coroutine stepping, wait-registration lifecycle, task-group execution, startup handshake, timer service, I/O drivers, or hosted execution modes. Those must be integrated in the CEP-003 dependency order rather than simulated here.

## Implementation sequence

1. Kernel and scheduler walking skeleton (CEP-003 Phase 2).
2. Wait registrations, wakeups, timers and deterministic facilities (Phase 3).
3. Cancellation delivery integrated with kernel task states and abort functions (Phase 4).
4. TaskGroup, startup handshake, exception aggregation and synchronization (Phase 5).

The current code supplies the stable model and internal contracts those phases build upon.

## Development

```bash
python -m pip install -e '.[test]'
pytest
```

Python 3.14+ is required by the current CEP target.
