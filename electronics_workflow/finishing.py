"""Apply the consolidated geometry finishing pass."""

from pathlib import Path


def run(board: Path, output: Path, config: Path | None = None) -> None:
    """Apply the consolidated geometry finishing pass.

    Combine local repairs in a single pass.
    Write a finished candidate, edit journal, and rule-check delta to output.
    This stub raises NotImplementedError before reading or writing any files.
    """
    raise NotImplementedError("finishing is a stub")
