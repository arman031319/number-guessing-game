"""Number guessing game plus a binary search bot.

Run it with:  python guess.py
"""

import random


def play_human(low=1, high=100):
    """Let a person guess a secret number. Returns the number of valid guesses used."""
    secret = random.randint(low, high)
    attempts = 0

    while True:
        try:
            guess = int(input(f"Guess a number between {low} and {high}: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess < low or guess > high:
            print(f"Out of range. Pick a number from {low} to {high}.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print(f"Correct! You took {attempts} attempts.")
            return attempts


def play_bot(secret, low=1, high=100):
    """Binary search. Returns how many guesses the bot needs to find the secret."""
    if not low <= secret <= high:
        raise ValueError("secret must be inside the range")

    attempts = 0
    while low <= high:
        guess = (low + high) // 2  # always guess the middle of what is left
        attempts += 1
        if guess == secret:
            return attempts
        if guess < secret:
            low = guess + 1   # secret is above the guess
        else:
            high = guess - 1  # secret is below the guess


def play_linear_bot(secret, low=1, high=100):
    """Baseline bot: guesses low, low+1, low+2, ... until it is right."""
    if not low <= secret <= high:
        raise ValueError("secret must be inside the range")

    attempts = 0
    for guess in range(low, high + 1):
        attempts += 1
        if guess == secret:
            return attempts


def analyse(low, high):
    """Run both bots on every possible secret and print a summary."""
    secrets = range(low, high + 1)
    n = len(secrets)
    binary = [play_bot(s, low, high) for s in secrets]
    linear = [play_linear_bot(s, low, high) for s in secrets]

    print(f"Range {low}-{high} ({n} numbers)")
    print(f"  Binary bot: max {max(binary)}, average {sum(binary) / n:.2f}")
    print(f"  Linear bot: max {max(linear)}, average {sum(linear) / n:.2f}")
    # n.bit_length() equals floor(log2(n)) + 1, the exact worst case for binary search
    print(f"  Theory: binary max = floor(log2({n})) + 1 = {n.bit_length()}")


def main():
    print("1 = play the game, 2 = watch the bot, 3 = compare the bots")
    choice = input("Choose 1, 2 or 3: ").strip()

    if choice == "1":
        play_human()
    elif choice == "2":
        secret = random.randint(1, 100)
        print(f"Secret number: {secret}")
        print(f"The bot found it in {play_bot(secret)} guesses.")
    elif choice == "3":
        analyse(1, 100)
        print()
        analyse(1, 1000)
    else:
        print("Please choose 1, 2 or 3.")


if __name__ == "__main__":
    main()
