"""One-sentence alarm clock entry for make.fun: at 5:59 the alarm negotiates with 2 houseplants by the breakfast bar, and the basil has already signed."""

import os

ENTRY = "At 5:59, I found my alarm negotiating with 2 houseplants by the breakfast bar; the basil had already signed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()