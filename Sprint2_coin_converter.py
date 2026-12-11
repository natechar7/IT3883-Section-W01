"""
IT 3883 Final Exam - Sprint 2
Converts pseudo-English sentences describing coins into dollar amounts.
Example: "1 penny and 2 nickels" -> 0.11

Changes from Sprint 1:
  - Adds in whole cents, so there are no floating point rounding errors
  - Always shows two decimal places
  - Ignores capitalization, extra spaces and a trailing period
  - Accepts comma-separated lists ("1 penny, 2 dimes, and 3 quarters")
  - Shows a helpful message for bad input instead of crashing
  - Converts sentences until the user presses Enter on a blank line
"""

import re

# Value of each denomination in CENTS, in singular and plural form
COIN_CENTS = {
    "penny": 1, "pennies": 1,
    "nickel": 5, "nickels": 5,
    "dime": 10, "dimes": 10,
    "quarter": 25, "quarters": 25,
}

# Phrases are separated by "and", by a comma, or by a comma then "and".
# A comma must be followed by a space, so "1,000" stays in one piece.
SEPARATOR = re.compile(r",\s+and\s+|,\s+|\s+and\s+")

# A quantity is plain digits ("1000") or digits with commas ("1,000")
QUANTITY = re.compile(r"[0-9]+|[0-9]{1,3}(,[0-9]{3})+")


def convert(sentence):
    """Return the sentence's value as a string such as "4.30".

    Raises ValueError with a readable message if the sentence is invalid.
    """
    # Clean up the input so that small differences in typing do not matter
    cleaned = sentence.strip().lower().rstrip(".").strip()
    if not cleaned:
        raise ValueError("Please enter at least one coin amount.")

    total_cents = 0
    for phrase in SEPARATOR.split(cleaned):
        words = phrase.split()

        # Every phrase must be exactly one quantity and one denomination
        if len(words) != 2:
            raise ValueError(
                f"Could not understand '{phrase}'. Use a form like '2 dimes'.")
        quantity, coin = words

        if not QUANTITY.fullmatch(quantity):
            raise ValueError(f"'{quantity}' is not a whole number.")
        if coin not in COIN_CENTS:
            raise ValueError(f"'{coin}' is not a known coin.")

        total_cents += int(quantity.replace(",", "")) * COIN_CENTS[coin]

    # Split the cents into dollars and leftover cents (always two digits)
    return f"{total_cents // 100}.{total_cents % 100:02d}"


def main():
    """Convert sentences until the user enters a blank line."""
    print("Enter an amount in coins, or press Enter to quit.")
    while True:
        sentence = input("> ")
        if not sentence.strip():
            break
        try:
            print(convert(sentence))
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
