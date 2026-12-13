"""Write one deadpan excuse for being late to the grader output file."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I attended the wrong funeral, eulogized a "
    "stranger named Gerald, and his widow insisted I take home a casserole."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
        handle.flush()


if __name__ == "__main__":
    main()
