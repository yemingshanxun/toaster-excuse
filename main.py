"""One guilty toaster, one concrete grudge, one line (<=160 chars)."""

import os

LINE = (
    "You cranked me to seven, never emptied my crumb tray, and now you're "
    "surprised I cremated your sourdough? That wasn't breakfast, that was revenge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
