"""Funniest 3 AM Trading Bot Status Line.

Judge brief, in order: a status update an AI trading bot sends its
human at 3 AM, a laugh from surprise or recognition, a bot that
watched the market all night, instantly clear inside 140 characters,
scannable by a half-asleep human.

Shape: log form, status first, position sized to one legible bank
detail (Lailaizi, 1.75 kg Maltese), then the dog's sleep as the
risk policy and the last words turning on the human.
"""

import os

LINE = (
    "03:00 status: cut the position to 1.75 kg, Lailaizi size. "
    "She sleeps through red candles. So should you."
)


def get_line():
    # 104 characters, inside the 140-character gate.
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_line())


if __name__ == "__main__":
    main()
