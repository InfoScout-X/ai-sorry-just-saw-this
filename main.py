"""One Line, Real Laughs: Life With AI Assistants.

Asked it to sound human; it learned the worst human habit first.
Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
Revised: the double exclamation sells the fake-human enthusiasm.
"""

import os

TEXT = "I asked my AI assistant to sound more human, so now it replies 'sorry, just saw this!!' three days later."


def main() -> None:
    assert 1 <= len(TEXT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
