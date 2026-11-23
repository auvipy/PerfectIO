"""Kernel-owned task control block (TCB)."""
from __future__ import annotations
from contextvars import Context
from dataclasses import dataclass
from typing import Any, Coroutine
from .task_state import TaskState


@dataclass(slots=True, eq=False)
class TaskControlBlock:
    id: int
    name: str
    coroutine: Coroutine[Any, Any, Any]
    context: Context
    parent_id: int | None = None
    state: TaskState = TaskState.CREATED
    queued: bool = False
    send_value: Any = None
    throw_exception: BaseException | None = None
    result: Any = None
    exception: BaseException | None = None
    started: bool = False

    def transition(self, new_state: TaskState) -> None:
        allowed = {
            TaskState.CREATED: {TaskState.RUNNABLE},
            TaskState.RUNNABLE: {TaskState.RUNNING},
            TaskState.RUNNING: {TaskState.RUNNABLE, TaskState.WAITING,
                                TaskState.SUCCEEDED, TaskState.FAILED,
                                TaskState.CANCELLED},
            TaskState.WAITING: {TaskState.RUNNABLE},
        }
        if new_state is self.state:
            return
        if self.state.terminal or new_state not in allowed.get(self.state, set()):
            raise RuntimeError(f"invalid task transition: {self.state.value} -> {new_state.value}")
        self.state = new_state

    def finish(self, *, result: Any = None, exception: BaseException | None = None) -> None:
        if self.state is not TaskState.RUNNING:
            raise RuntimeError("only a running task can finish")
        self.result = result
        self.exception = exception
        if exception is None:
            terminal = TaskState.SUCCEEDED
        else:
            from perfectio._cancellation.exceptions import Cancelled
            terminal = TaskState.CANCELLED if isinstance(exception, Cancelled) else TaskState.FAILED
        self.transition(terminal)
