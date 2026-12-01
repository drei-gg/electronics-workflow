"""Route a placed PCB under project constraints."""

from pathlib import Path


def run(board: Path, output: Path, config: Path | None = None) -> None:
    """Route a placed PCB under project constraints.

    Use board rules and config overrides.
    Write a candidate and connectivity report to output.
    This stub raises NotImplementedError before reading or writing any files.
    """
    raise NotImplementedError("routing is a stub")
