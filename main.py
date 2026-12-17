"""Entry for make.fun: One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to /output/entry.txt.
No input, no network, no dependencies: one hardcoded line.
"""

import os

LINE = "I die at the finale on purpose: you named me 'Pretty Fly for a Wi-Fi,' hid me behind the TV, and only ever touch me to unplug me."


def check_gate(text):
    # The sealed gate wants 1 to 280 UTF-8 characters, not only whitespace.
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "the confession is exactly one line"
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check_gate(LINE))


if __name__ == "__main__":
    main()
