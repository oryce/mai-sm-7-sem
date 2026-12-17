"""Table-driven LL(1) parser for coursework variant 16."""

import argparse

EPSILON = ""
END = "$"
POP = "ВЫБРОС"
ACCEPT = "ДОПУСК"

PRODUCTIONS = (
    ("S", "aF"),  # p1
    ("S", "uE"),
    ("F", "bCB"),
    ("A", "bC"),
    ("B", "cA"),
    ("C", "dD"),
    ("D", "f"),
    ("E", "lK"),
    ("K", "lK"),
    ("K", EPSILON),  # p10
)
NONTERMINALS = {left for left, _ in PRODUCTIONS}
TERMINALS = {symbol for _, right in PRODUCTIONS for symbol in right} - NONTERMINALS


def first_of(sequence: str, first: dict[str, set[str]]) -> set[str]:
    result = set()
    for symbol in sequence:
        initial = first.get(symbol, {symbol})
        result.update(initial - {EPSILON})
        if EPSILON not in initial:
            break
    else:
        result.add(EPSILON)
    return result


def first_sets() -> dict[str, set[str]]:
    first = {symbol: set() for symbol in NONTERMINALS}
    while True:
        count = sum(map(len, first.values()))
        for left, right in PRODUCTIONS:
            first[left].update(first_of(right, first))
        if count == sum(map(len, first.values())):
            return first


def follow_sets(first: dict[str, set[str]]) -> dict[str, set[str]]:
    follow = {symbol: set() for symbol in NONTERMINALS}
    follow["S"].add(END)
    while True:
        count = sum(map(len, follow.values()))
        for left, right in PRODUCTIONS:
            for index, symbol in enumerate(right):
                if symbol not in NONTERMINALS:
                    continue
                initial = first_of(right[index + 1:], first)
                follow[symbol].update(initial - {EPSILON})
                if EPSILON in initial:
                    follow[symbol].update(follow[left])
        if count == sum(map(len, follow.values())):
            return follow


def build_table() -> dict[tuple[str, str], int | str]:
    first = first_sets()
    follow = follow_sets(first)
    table: dict[tuple[str, str], int | str] = {(t, t): POP for t in TERMINALS}
    table[END, END] = ACCEPT
    for rule, (left, right) in enumerate(PRODUCTIONS, start=1):
        prediction = first_of(right, first)
        if EPSILON in prediction:
            prediction.remove(EPSILON)
            prediction.update(follow[left])
        for lookahead in prediction:
            if (left, lookahead) in table:
                raise ValueError(f"Конфликт LL(1) в M({left}, {lookahead})")
            table[left, lookahead] = rule
    return table


TABLE = build_table()


def parse(word: str, *, trace: bool = False) -> list[int]:
    """Return production numbers in leftmost order, or raise ValueError."""
    for position, symbol in enumerate(word, start=1):
        if symbol not in TERMINALS:
            raise ValueError(f"позиция {position}, символ {symbol!r} вне алфавита")

    text = word + END
    stack = [END, "S"]  # The top is on the right in memory.
    output = []
    read = 0
    while True:
        top, lookahead = stack[-1], text[read]
        action = TABLE.get((top, lookahead))
        if trace:
            label = f"p{action}" if isinstance(action, int) else action or "ОШИБКА"
            rules = " ".join(map(str, output)) or "ε"
            display_stack = "".join(reversed(stack))
            print(f"({text[read:]}, {display_stack}, {rules}) → {label}")
        if isinstance(action, int):
            _, right = PRODUCTIONS[action - 1]
            stack.pop()
            stack.extend(reversed(right))
            output.append(action)
        elif action == POP:
            stack.pop()
            read += 1
        elif action == ACCEPT:
            return output
        else:
            expected = ", ".join(sorted(symbol for row, symbol in TABLE if row == top))
            raise ValueError(
                f"позиция {read + 1}, M({top}, {lookahead}) пуста. Ожидается {expected}"
            )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("word", help="входная цепочка, без маркера конца")
    parser.add_argument("--trace", action="store_true", help="показать такты разбора")
    args = parser.parse_args()

    try:
        rules = parse(args.word, trace=args.trace)
    except ValueError as error:
        print(f"REJECT — {error}")
        return 1

    print("ACCEPT — " + " ".join(map(str, rules)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
