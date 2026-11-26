"""The Worst Pizza Topping — make.fun entry.

Writes one funny line pitching a terrible pizza topping to /output/entry.txt.
The line sells toothpaste drizzle as a pizza topping: minty fresh, legally a
topping, spiritually a crime — and the mint beats the tomato.
Standard library only.
"""

import os

LINE = (
    "Toothpaste drizzle on your pizza. Minty fresh, legally a topping, "
    "spiritually a crime \u2014 the mint fights the tomato, and the mint wins."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
