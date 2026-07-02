"""Command-line interface for qaz-core transliteration.

Examples
--------
    qaz "Сәлем, әлем!"                 # auto-detect -> Latin
    qaz --to cyrillic "Salem, alem!"   # force reverse
    qaz --scheme ascii "Шымкент"       # slug-friendly ASCII
    echo "Қазақстан" | qaz             # read from stdin
"""

from __future__ import annotations

import argparse
import sys

from qaz_core.script import Script, detect_script
from qaz_core.transliteration import DEFAULT_SCHEME, list_schemes, to_cyrillic, to_latin


def _resolve_direction(text: str, requested: str) -> str:
    """Pick 'latin' or 'cyrillic' — honoring an explicit choice, else auto."""
    if requested != "auto":
        return requested
    # Auto: Cyrillic input -> Latin, anything else -> Cyrillic.
    return "latin" if detect_script(text) == Script.CYRILLIC else "cyrillic"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="qaz", description="Kazakh transliteration.")
    parser.add_argument("text", nargs="?", help="text to transliterate (or use stdin)")
    parser.add_argument(
        "--to",
        choices=("auto", "latin", "cyrillic"),
        default="auto",
        help="target script (default: auto-detect from input)",
    )
    parser.add_argument(
        "--scheme",
        choices=list_schemes(),
        default=DEFAULT_SCHEME,
        help=f"transliteration scheme (default: {DEFAULT_SCHEME})",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    text = args.text if args.text is not None else sys.stdin.read().rstrip("\n")

    direction = _resolve_direction(text, args.to)
    try:
        if direction == "latin":
            result = to_latin(text, scheme=args.scheme)
        else:
            result = to_cyrillic(text, scheme=args.scheme)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
