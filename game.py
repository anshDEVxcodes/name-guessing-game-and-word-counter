"""
Project 02: Number Guessing Game & Word Counter
- Random library integration
- Attempt counter & scoring system
- Text file reading and word frequency analysis
"""

import random
import string
from collections import Counter


# ---------------------------------------------------------------
# Part 1: Number Guessing Game
# ---------------------------------------------------------------
def guessing_game():
    levels = {"1": ("Easy", 1, 20, 8), "2": ("Medium", 1, 50, 6), "3": ("Hard", 1, 100, 5)}

    print("\n=== NUMBER GUESSING GAME ===")
    print("Choose difficulty:")
    for key, (name, low, high, tries) in levels.items():
        print(f"  {key}. {name} (number between {low}-{high}, {tries} attempts)")

    choice = input("Enter 1, 2 or 3: ").strip()
    if choice not in levels:
        print("Invalid choice, defaulting to Medium.")
        choice = "2"

    name, low, high, max_attempts = levels[choice]
    secret = random.randint(low, high)
    attempts = 0

    print(f"\nI'm thinking of a number between {low} and {high}.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Your guess: "))
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            # Scoring: more unused attempts = higher score
            score = (max_attempts - attempts + 1) * 100
            print(f"\nCorrect! You guessed it in {attempts} attempt(s).")
            print(f"Your score: {score}")
            return score

    print(f"\nOut of attempts! The number was {secret}.")
    print("Your score: 0")
    return 0


# ---------------------------------------------------------------
# Part 2: Word Counter
# ---------------------------------------------------------------
def word_counter():
    print("\n=== WORD COUNTER ===")
    filename = input("Enter text file name (e.g. sample.txt): ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return

    # Clean text: lowercase and remove punctuation
    cleaned = text.lower().translate(str.maketrans("", "", string.punctuation))
    words = cleaned.split()

    if not words:
        print("The file is empty.")
        return

    frequency = Counter(words)

    print(f"\nTotal words      : {len(words)}")
    print(f"Unique words     : {len(frequency)}")
    print(f"Total characters : {len(text)}")
    print(f"Total lines      : {len(text.splitlines())}")

    print("\nTop 10 most common words:")
    for rank, (word, count) in enumerate(frequency.most_common(10), start=1):
        print(f"  {rank:>2}. {word:<15} {count}")

    search = input("\nSearch a word (press Enter to skip): ").strip().lower()
    if search:
        print(f"'{search}' appears {frequency.get(search, 0)} time(s).")


# ---------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------
def main():
    total_score = 0
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Play Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            total_score += guessing_game()
            print(f"Total score so far: {total_score}")
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()
