"""List workflow stages or invoke one on a project board."""

import argparse
import sys
from pathlib import Path

from . import electrical, finishing, quality, rounding, routing, thermal

STAGES = {
    "routing": routing,
    "quality": quality,
    "rounding": rounding,
    "finishing": finishing,
    "electrical": electrical,
    "thermal": thermal,
}


def main() -> int:
    """Dispatch one stage and propagate failures, with exit code 3 for a stub."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="show stages in workflow order")
    run = commands.add_parser("run", help="run a single stage")
    run.add_argument("stage", choices=STAGES)
    run.add_argument("board", type=Path, help="input PCB file")
    run.add_argument("--output", type=Path, required=True, help="stage output directory")
    run.add_argument("--config", type=Path, help="project-specific stage configuration")
    args = parser.parse_args()

    if args.command == "list":
        for name, module in STAGES.items():
            print(f"{name:<12} {module.__doc__}")
        return 0

    for path in (args.board, args.config):
        if path is not None and not path.is_file():
            run.error(f"expected an existing file: {path}")
    try:
        STAGES[args.stage].run(args.board, args.output, args.config)
    except NotImplementedError as exc:
        print(exc, file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
