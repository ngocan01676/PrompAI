#!/usr/bin/env python3
"""Generate EMS script: send N identical commands to one NE."""

import argparse
from pathlib import Path


def build_command(command: str, ne: str, extra_params: str | None = None) -> str:
    command = command.strip().rstrip(";")
    ne = ne.strip().strip('"')
    line = f"{command}: ne = {ne}"
    if extra_params:
        line = f"{line}, {extra_params.strip().rstrip(';')}"
    return f"{line};"


def generate_script(
    command: str,
    ne: str,
    count: int,
    extra_params: str | None = None,
) -> str:
    cmd_line = build_command(command, ne, extra_params)
    return "\n".join(cmd_line for _ in range(count)) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate EMS batch script for repeated commands on one NE."
    )
    parser.add_argument(
        "--command",
        default="SHW CELL",
        help='Command action, e.g. "SHW CELL" or "SHW BININFO" (default: SHW CELL)',
    )
    parser.add_argument(
        "--ne",
        required=True,
        help='Target NE, e.g. 172.16.31.212 or gHI02207 or per_Gnb0173',
    )
    parser.add_argument(
        "--count",
        type=int,
        default=100,
        help="Number of repeated commands (default: 100)",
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

    content = generate_script(args.command, args.ne, args.count, args.extra)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(content, encoding="utf-8")
    print(f"Generated {args.count} commands -> {args.output}")


if __name__ == "__main__":
    main()
