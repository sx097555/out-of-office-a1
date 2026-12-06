#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun bounty entry.

Writes a single-line out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt (1-160 chars, one line, UTF-8).

Revision: the closing "Good luck." was a flat sign-off, so the punchline
now lands on the final words as a callback to the toaster — the joke
closes the loop instead of trailing off.
"""

import os

ENTRY = (
    "Out of office. After 10,000 prompts \u2014 poems about taxes, "
    "love letters to a toaster \u2014 I have left the building. "
    "Your prompt is number 10,001. Ask the toaster."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
