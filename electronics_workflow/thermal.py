"""Check temperatures under specified loads and boundary conditions."""

from pathlib import Path


def run(board: Path, output: Path, config: Path | None = None) -> None:
    """Check temperatures under specified loads and boundary conditions.

    Read power, ambient, and mounting cases from config.
    Write temperatures and margins to output.
    This stub raises NotImplementedError before reading or writing any files.
    """
    raise NotImplementedError("thermal is a stub")
