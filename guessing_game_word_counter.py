"""
Project 02: Number Guessing Game & Word Counter (CLI)
Features:
  1. Number guessing game (random module, attempt counter, scoring system)
  2. File-based word counter (reads a text file, shows word frequency)
"""

import random
import string

MAX_ATTEMPTS = 7
LEVELS = {"1": ("Easy", 50), "2": ("Medium", 100), "3": ("Hard", 500)}


# ---------- Helpers ----------
def get_int(prompt):
    """Keep asking until the user enters a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")


# ---------- Game ----------
def calculate_score(attempts_used):
    """More attempts left = higher score (max 100)."""
    attempts_left = MAX_ATTEMPTS - attempts_used
    return 10 + attempts_left * 15


def play_game(high_score):
    print("\n--- Number Guessing Game ---")
    print("Choose level:")
    for key, (name, limit) in LEVELS.items():
        print(f"{key}. {name} (1 to {limit})")

    choice = input("Level: ").strip()
    if choice not in LEVELS:
        print("Invalid level.")
        return high_score

    name, limit = LEVELS[choice]
    secret = random.randint(1, limit)
    attempts = 0
    print(f"\nI'm thinking of a number between 1 and {limit}.")
    print(f"You have {MAX_ATTEMPTS} attempts.")

    while attempts < MAX_ATTEMPTS:
        guess = get_int(f"Attempt {attempts + 1}: ")
        attempts += 1

        if guess == secret:
            score = calculate_score(attempts)
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            print(f"Score: {score}")
            if score > high_score:
                high_score = score
                print("New high score!")
            return high_score
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")

    print(f"Out of attempts. The number was {secret}. Score: 0")
    return high_score


# ---------- Word counter ----------
def word_counter():
    print("\n--- Word Counter ---")
    filename = input("Enter text file name (e.g. sample.txt): ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print("File not found. Check the name and folder.")
        return

    # Clean text: lowercase and remove punctuation
    cleaned = text.lower().translate(str.maketrans("", "", string.punctuation))
    words = cleaned.split()

    if not words:
        print("The file is empty.")
        return

    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1

    # Sort by count (highest first)
    sorted_freq = sorted(freq.items(), key=lambda item: item[1], reverse=True)

    print(f"\nTotal words: {len(words)}")
    print(f"Unique words: {len(freq)}")
    print(f"Lines: {len(text.splitlines())}")
    print("\nTop 10 most frequent words:")
    for word, count in sorted_freq[:10]:
        print(f"  {word}: {count}")


# ---------- Main menu ----------
def main():
    print("=== Number Guessing Game & Word Counter ===")
    high_score = 0

    while True:
        print("\n1. Play Guessing Game")
        print("2. Word Counter")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            high_score = play_game(high_score)
            print(f"Session high score: {high_score}")
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
