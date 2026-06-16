#!/usr/bin/env python3
"""Generate EMS batch script with repeated commands on one or many NEs."""

import argparse
from pathlib import Path


def build_command(command: str, ne: str, extra_params: str | None = None) -> str:
    command = command.strip().rstrip(";")
    ne = ne.strip().strip('"')
    line = f"{command}: ne = {ne}"
    if extra_params:
        line = f"{line}, {extra_params.strip().rstrip(';')}"
    return f"{line};"


def ne_name(prefix: str, index: int, width: int) -> str:
    return f"{prefix}{index:0{width}d}"


def generate_script(
    command: str,
    nes: list[str],
    extra_params: str | None = None,
) -> str:
    lines = [build_command(command, ne, extra_params) for ne in nes]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate EMS batch script for commands on one or many NEs."
    )
    parser.add_argument(
        "--command",
        default="SHW CELL",
        help='Command action, e.g. "SHW CELL" or "SHW BININFO" (default: SHW CELL)',
    )
    parser.add_argument(
        "--ne",
        help='Single NE for repeat mode, e.g. 172.16.31.212 or per_Gnb0173',
    )
    parser.add_argument(
        "--ne-prefix",
        help='NE name prefix for list mode, e.g. "per_Gnb" -> per_Gnb0001..per_Gnb0100',
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="Start index for NE list mode (default: 1)",
    )
    parser.add_argument(
        "--end",
        type=int,
        default=100,
        help="End index for NE list mode (default: 100)",
    )
    parser.add_argument(
        "--pad",
        type=int,
        default=4,
        help="Zero-pad width for NE index (default: 4)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=100,
        help="Repeat count when using --ne (default: 100)",
    )
    parser.add_argument(
        "--extra",
        default=None,
        help='Extra parameters, e.g. "CardType= CU" for SHW BININFO',
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("scripts/tc_100_commands_same_ne.txt"),
        help="Output script file path",
    )
    args = parser.parse_args()

    if args.ne_prefix:
        nes = [
            ne_name(args.ne_prefix, i, args.pad)
            for i in range(args.start, args.end + 1)
        ]
    elif args.ne:
        nes = [args.ne] * args.count
    else:
        parser.error("Provide --ne-prefix for list mode or --ne for repeat mode.")

    content = generate_script(args.command, nes, args.extra)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(content, encoding="utf-8")
    print(f"Generated {len(nes)} commands -> {args.output}")


if __name__ == "__main__":
    main()
