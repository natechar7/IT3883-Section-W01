"""
IT 3883 Final Exam - Sprint 1
Converts a pseudo-English sentence describing coins into a dollar amount.
Example: "1 penny and 2 nickels" -> 0.11
"""

# Dollar value of each denomination, in singular and plural form
COIN_VALUES = {
    "penny": 0.01, "pennies": 0.01,
    "nickel": 0.05, "nickels": 0.05,
    "dime": 0.10, "dimes": 0.10,
    "quarter": 0.25, "quarters": 0.25,
}


def convert(sentence):
    """Return the dollar value of the coins described in the sentence."""
    total = 0
    # Each "quantity denomination" phrase is separated by the word "and"
    for phrase in sentence.split(" and "):
        quantity, coin = phrase.split()
        total += int(quantity) * COIN_VALUES[coin]
    return total


def main():
    """Ask the user for one sentence and print its dollar value."""
    sentence = input("Enter an amount in coins: ")
    print(convert(sentence))


if __name__ == "__main__":
    main()
