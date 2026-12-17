from __future__ import annotations

import string


class KA:

    def __init__(self) -> None:
        digits = set(string.digits)
        self.end_symbol = "<END>"
        self.alphabet = digits | {self.end_symbol}
        self.states = {"Q0", "Q1", "Q2", "Q3", "Q4", "Q5", "Q6"}
        self.start_state = "Q0"
        self.final_states = {"Q6"}
        self.rules: dict[tuple[str, str], str] = {
            ("Q5", self.end_symbol): "Q6",
        }
        chain = ["Q0", "Q1", "Q2", "Q3", "Q4", "Q5"]
        for current, following in zip(chain, chain[1:]):
            for symbol in digits:
                self.rules[(current, symbol)] = following

    def accepts(self, text: str) -> bool:
        state = self.start_state

        for symbol in [*text, self.end_symbol]:
            if symbol not in self.alphabet:
                return False
            state = self.rules.get((state, symbol))
            if state is None:
                return False

        return state in self.final_states


def main() -> int:
    ka = KA()
    text = input("Enter a ZIP code: ")
    accepted = ka.accepts(text)
    verdict = "ACCEPT" if accepted else "REJECT"
    print(f"{text!r}: {verdict}")

    return 0 if accepted else 1


if __name__ == "__main__":
    raise SystemExit(main())
