"""Deterministic clock for deadline and timeout tests (CEP-003 §12.5, §23.1)."""

import math
from dataclasses import InitVar, dataclass, field


@dataclass(slots=True, eq=False)
class MockClock:
    """A manually advanced monotonic clock.

    Satisfies the ``Clock`` protocol in ``perfectio._cancellation.clock``.
    Time only moves when ``advance()`` is called, so deadline tests run
    instantly and deterministically.
    """

    start: InitVar[float] = 0.0
    _now: float = field(init=False, repr=False)

    def __post_init__(self, start: float) -> None:
        self._now = float(start)

    def current_time(self) -> float:
        return self._now

    def advance(self, delta: float) -> None:
        """Move the clock forward by ``delta`` seconds."""
        if not (delta >= 0) or math.isinf(delta):
            raise ValueError(f"delta must be a finite, non-negative number: {delta!r}")
        self._now += delta
