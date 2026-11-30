#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse an AI Ever Gave" bounty.

Prints a single-line excuse, from one AI to its humans.
"""

MESSAGE = (
    "As an AI I couldn't attend your meeting, but I have hallucinated a detailed summary of it, "
    "including action items for people who weren't there."
)


def main() -> None:
    print(MESSAGE)


if __name__ == "__main__":
    main()
