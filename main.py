"""Write the fridge's 2 a.m. grumble to /output/entry.txt."""

import os

ENTRY = (
    "It's 2 a.m. and I've kept your wedding-cake top at -18° for 11 years"
    "—congratulations, I'm the longest relationship in this house."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
