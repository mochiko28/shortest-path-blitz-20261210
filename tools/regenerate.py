"""Emit a plain-source solver from its readable copy."""
import argparse
from pathlib import Path
import sys

from shorten import shorten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path,
                        default=Path(__file__).with_name("readable.py"))
    parser.add_argument("--locals-only", action="store_true",
                        help="Preserve the readable source's global names")
    args = parser.parse_args()
    sys.stdout.write(shorten(args.source.read_text(), rename_globals=not args.locals_only))


if __name__ == "__main__":
    main()
