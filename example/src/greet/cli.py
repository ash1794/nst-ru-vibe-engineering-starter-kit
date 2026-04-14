import argparse
import sys

from greet.core import GREETINGS, greet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="greet", description="Print a greeting.")
    parser.add_argument("name", help="who to greet")
    parser.add_argument(
        "--lang",
        choices=sorted(GREETINGS.keys()),
        help="language code (overrides GREET_LANG env var)",
    )
    args = parser.parse_args(argv)

    try:
        print(greet(args.name, lang=args.lang))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
