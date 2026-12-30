from __future__ import annotations

from pathlib import Path

from evidoc.application.located_result import LocatedResult, latest_attempts
from evidoc.application.result_repository import ResultRepository


class MergeResultsUseCase:
    def __init__(self, repository: ResultRepository) -> None:
        self._repository = repository

    def execute(self, input_dirs: list[Path], output_dir: Path) -> Path:
        if not input_dirs:
            raise ValueError("At least one metadata directory is required")
        selected: dict[str, LocatedResult] = {}
        for directory in input_dirs:
            if not directory.is_dir():
                raise ValueError(f"Metadata directory does not exist: {directory}")
            for located in latest_attempts(self._repository.load_located_results(directory)):
                # Later directories replace the complete earlier attempt.
                selected[located.case_key] = located
        if not selected:
            raise ValueError("No test results found in the metadata directories")
        return self._repository.save_merged_results(output_dir, list(selected.values()))
