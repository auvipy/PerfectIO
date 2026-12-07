"""PerfectIO: an independent structured-concurrency runtime (early draft)."""

from __future__ import annotations

import re
from dataclasses import dataclass

from ._cancellation.exceptions import Cancelled
from ._core.task_state import TaskInfo, TaskState
from ._core.traps import checkpoint
from ._runtime import Runtime, run

__version__ = "0.0.1a1"
__author__ = "Asif Saif Uddin"
__contact__ = "auvipy@gmail.com"
__homepage__ = "https://github.com/auvipy/PerfectIO"
__license__ = "AGPL-3.0-only"


@dataclass(frozen=True, slots=True)
class VersionInfo:
    major: int
    minor: int
    micro: int
    releaselevel: str = "final"
    serial: int = 0


_match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(?:([a-zA-Z]+)(\d+))?", __version__)
if _match is None:
    raise ValueError(f"Invalid version string: {__version__!r}")

_major, _minor, _micro, _rel, _ser = _match.groups()
version_info = VERSION = VersionInfo(
    major=int(_major),
    minor=int(_minor),
    micro=int(_micro),
    releaselevel=_rel or "final",
    serial=int(_ser) if _ser is not None else 0,
)

del _match, _major, _minor, _micro, _rel, _ser, re

__all__ = (
    "VERSION",
    "VersionInfo",
    "Cancelled",
    "Runtime",
    "TaskInfo",
    "TaskState",
    "__author__",
    "__contact__",
    "__homepage__",
    "__license__",
    "__version__",
    "checkpoint",
    "run",
    "version_info",
)
