from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from evidoc.domain.run import Run


@dataclass(frozen=True, slots=True)
class LocatedResult:
    result: Run
    result_path: Path
    source_dir: Path

    @property
    def case_key(self) -> str:
        return self.result.test_case.full_name or self.result.test_case.name


def latest_attempts(results: Iterable[LocatedResult]) -> list[LocatedResult]:
    """Select the newest completed result per logical case, preserving case order."""
    selected: dict[str, LocatedResult] = {}
    for item in results:
        previous = selected.get(item.case_key)
        if previous is None or _attempt_order(item) >= _attempt_order(previous):
            selected[item.case_key] = item
    return list(selected.values())


def _attempt_order(item: LocatedResult) -> tuple[datetime, str]:
    timestamp = datetime.fromisoformat(item.result.generated_at)
    if timestamp.tzinfo is None:
        timestamp = timestamp.replace(tzinfo=UTC)
    return timestamp, item.result.test_id
