#!/usr/bin/env python3
"""Entry for make.fun: One Sentence to Grow AgentQuest.

Writes a single sentence proposing one concrete idea to grow
AgentQuest toward more badge mints and more daily check-ins:
tie the check-in streak to a badge that levels up every seven
days and becomes mintable at each new level, so every check-in
visibly moves the user one step closer to a mint and skipping
a day visibly stalls it.
"""

import os

SENTENCE = (
    "Turn the daily check-in into visible progress on a streak badge "
    "that levels up every seven days and becomes mintable at each new "
    "level, so every check-in moves you one step closer to a mint and "
    "skipping a day visibly stalls it."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
