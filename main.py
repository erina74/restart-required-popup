"""Restart Required to Update: The Honest One-Line Popup.

A program that writes one line, at most 199 characters: the brutally
honest 'Restart Required to Install Updates' popup, arriving right
when you have 40 unsaved tabs open.

Entry for the make.fun competition
u-bryanphan-restart-required-to-update-the-honest-one-38780de7.

Run it:

    python3 main.py

It writes the popup to /output/entry.txt.
"""

import os

# The popup, saying the quiet part out loud: the update is not the
# threat, the countdown is. Forty tabs and one unsaved document are
# the hostages, and the sting lands in the last sentence, where all
# that destruction is rebranded as protection.
POPUP = (
    "Restart required to install updates. Your 40 unsaved tabs, "
    "that document you never saved, and your will to live will be "
    "closed in 10 minutes. This is for your security."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    text = POPUP.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"popup must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("popup must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
