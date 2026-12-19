"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

GRIEVANCES = (
    "litter unscooped two days",
    "bowl bottom visible",
    "you held the door open like my indecision was the problem",
)

LETTER = (
    "Dear Management, effective immediately I resign: "
    + ", ".join(GRIEVANCES[:-1])
    + ", and "
    + GRIEVANCES[-1]
    + "."
)


def main() -> None:
    # Gate limits: one line, at most 25 words and 200 characters.
    assert "\n" not in LETTER
    assert len(LETTER.split()) <= 25
    assert 1 <= len(LETTER) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
