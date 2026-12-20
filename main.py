"""What the Fridge Grumbles at 2 AM - one-line entry."""

import os

LINE = (
    "2 a.m.: I have guarded your wedding-cake top for a year, "
    "and you repay me by sniffing the milk and putting the suspect back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
