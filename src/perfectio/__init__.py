# SPDX-FileCopyrightText: 2026 Asif Saif Uddin <auvipy@gmail.com>
# SPDX-License-Identifier: AGPL-3.0-only

"""PerfectIO: an independent structured-concurrency runtime (early draft)."""

from dataclasses import dataclass
from importlib.metadata import PackageNotFoundError, version
import re

from ._cancellation.exceptions import Cancelled
from ._core.task_state import TaskInfo, TaskState
from ._core.traps import checkpoint
from ._runtime import Runtime, run

__author__ = "Asif Saif Uddin"
__contact__ = "auvipy@gmail.com"
__homepage__ = "https://github.com/auvipy/PerfectIO"
__license__ = "AGPL-3.0-only"

try:
    __version__ = version("perfectio")
except PackageNotFoundError:
    __version__ = "0.0.1a1"


@dataclass(frozen=True, slots=True, order=True)
class VersionInfo:
    major: int
    minor: int
    micro: int
    releaselevel: str = "final"
    serial: int = 0


_PEP440_RE = re.compile(
    r"^(\d+)\.(\d+)\.(\d+)"
    r"(?:([a-zA-Z]+)(\d+))?"
    r"(?:\.post(\d+))?"
    r"(?:\.dev(\d+))?"
    r"(?:\+([a-zA-Z0-9._-]+))?$"
)
_match = _PEP440_RE.fullmatch(__version__)
if _match is None:
    raise ValueError(f"Invalid version string: {__version__!r}")

_major, _minor, _micro, _rel, _ser, _post, _dev, _local = _match.groups()
_level = _rel or ("dev" if _dev is not None else ("post" if _post is not None else "final"))
_serial = int(_ser or _dev or _post or 0)

version_info = VERSION = VersionInfo(
    major=int(_major),
    minor=int(_minor),
    micro=int(_micro),
    releaselevel=_level,
    serial=_serial,
)

del (
    PackageNotFoundError,
    dataclass,
    re,
    version,
    _PEP440_RE,
    _match,
    _major,
    _minor,
    _micro,
    _rel,
    _ser,
    _post,
    _dev,
    _local,
    _level,
    _serial,
)

__all__ = (
    "VERSION",
    "VersionInfo",
    "Cancelled",
    "Runtime",
    "TaskInfo",
    "TaskState",
    "checkpoint",
    "run",
    "version_info",
)
