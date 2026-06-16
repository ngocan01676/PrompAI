#!/usr/bin/env python3
"""
Generate EMS batch script: send N commands to the same NE.

Template format (from EMS Script dialog):
  COMMAND: ne = NE_NAME;
  COMMAND: ne = NE_NAME, CardType= CU;
"""

from __future__ import annotations

import argparse
from pathlib import Path


def build_command_line(
    command: str,
    ne: str,
    *,
    card_type: str | None = None,
    with_semicolon: bool = True,
) -> str:
    suffix = ";" if with_semicolon else ""
    if card_type:
        return f"{command}: ne = {ne}, CardType= {card_type}{suffix}"
    return f"{command}: ne = {ne}{suffix}"


def generate_script(
    ne: str,
    count: int,
    command: str = "SHW CELL",
    card_type: str | None = None,
) -> str:
    lines = [
        f"# Testcase: {count} commands to NE = {ne}",
        f"# Command: {command}",
        "",
    ]
    cmd = build_command_line(command, ne, card_type=card_type)
    lines.extend([cmd] * count)
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate EMS script with N identical commands for one NE."
    )
    parser.add_argument(
        "--ne",
        required=True,
        help='Target NE name or IP, e.g. gHI02207 or per_Gnb0173 or 172.16.31.212',
    )
    parser.add_argument(
        "--count",
        type=int,
        default=100,
        help="Number of commands to generate (default: 100)",
    )
    parser.add_argument(
        "--command",
        default="SHW CELL",
        help='EMS command without parameters, e.g. "SHW CELL", "SHW BININFO", "RST SW"',
    )
    parser.add_argument(
        "--card-type",
        default=None,
        help='Optional CardType for commands like SHW BININFO, e.g. CU',
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("testcase_100_commands.script"),
        help="Output script file path",
    )
    args = parser.parse_args()

    content = generate_script(
        ne=args.ne,
        count=args.count,
        command=args.command,
        card_type=args.card_type,
    )
    args.output.write_text(content, encoding="utf-8")
    print(f"Generated {args.count} commands -> {args.output}")


if __name__ == "__main__":
    main()
