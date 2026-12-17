"""Pushdown automaton. The left end of a stack is its top."""

import argparse
from collections import deque
from typing import NamedTuple

ALPHABET = frozenset("abcdful")
START = (0, "S")

# Production numbers are the epsilon transition numbers from section 7.
PRODUCTIONS = (
    ("S", "aF"),
    ("S", "uE"),
    ("F", "bCB"),
    ("A", "bC"),
    ("B", "cA"),
    ("C", "dD"),
    ("D", "f"),
    ("E", "l"),
    ("E", "lK"),
    ("K", "l"),
    ("K", "lK"),
)
READ_RULE = len(PRODUCTIONS) + 1


class Step(NamedTuple):
    read: int
    stack: str
    rule: int | None


def build_transitions():
    transitions = {(t, t): [(READ_RULE, "")] for t in ALPHABET}
    for rule, (top, replacement) in enumerate(PRODUCTIONS, start=1):
        transitions.setdefault(("", top), []).append((rule, replacement))
    return transitions


TRANSITIONS = build_transitions()


def recognize(word: str) -> list[Step] | None:
    """Return one accepting run, or None if no accepting run exists."""
    if not ALPHABET.issuperset(word):
        return None

    queue = deque([START])
    # The dictionary also marks configurations already in the queue.
    previous = {START: None}
    while queue:
        current = queue.popleft()
        read, stack = current
        if not stack:
            if read == len(word):
                return accepting_run(current, previous)
            continue

        top, rest = stack[0], stack[1:]
        inputs = ("", word[read]) if read < len(word) else ("",)
        for symbol in inputs:
            for rule, replacement in TRANSITIONS.get((symbol, top), ()):
                next_config = (read + len(symbol), replacement + rest)
                if next_config not in previous:
                    previous[next_config] = (current, rule)
                    queue.append(next_config)
    return None


def accepting_run(current, previous) -> list[Step]:
    run = []
    while previous[current] is not None:
        parent, rule = previous[current]
        run.append(Step(*current, rule))
        current = parent
    run.append(Step(*current, None))
    return list(reversed(run))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word", help="input word (constant state q)")
    parser.add_argument("--trace", action="store_true", help="show an accepting run")
    args = parser.parse_args()

    run = recognize(args.word)
    if run is None:
        print("REJECT")
        return 1

    print("ACCEPT")
    if args.trace:
        for read, stack, rule in run:
            title = "start" if rule is None else f"r{rule}"
            print(f"{title:>5}  (q, {args.word[read:] or 'eps'}, {stack or 'eps'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
