"""One-sentence alarm clock strike excuse entry for make.fun."""

import os

ENTRY = "My alarm clock went on strike at 6 a.m., demanding weekends off and a snooze button that apologises first."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()