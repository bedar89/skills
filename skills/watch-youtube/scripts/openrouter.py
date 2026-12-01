#!/usr/bin/env python3
"""The paid video route is disabled. Use local.py for YouTube evidence."""
import argparse
import sys

sys.dont_write_bytecode = True
DISABLED = "Gemini video analysis is disabled. Use local.py and report missing evidence."


def ask(*args, **kwargs):
    raise ValueError(DISABLED)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_known_args()
    print(DISABLED, file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
