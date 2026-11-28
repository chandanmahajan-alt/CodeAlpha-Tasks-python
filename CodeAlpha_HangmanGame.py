"""CodeAlpha Python Internship - Task 1: Hangman Game

A simple text-based Hangman game.
- 5 predefined words
- 6 incorrect guesses allowed
- Console input/output only
"""

import random

WORDS = ["python", "keyboard", "internship", "variable", "function"]
MAX_WRONG = 6

STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========""",
]


def show_word(word, guessed):
    """Return the word with unguessed letters hidden, e.g. 'p _ t h _ n'."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play_round():
    word = random.choice(WORDS)
    guessed = []   # every letter the player has tried
    wrong = 0

    print("\n=== HANGMAN ===")
    print(f"I'm thinking of a {len(word)}-letter word. You can miss {MAX_WRONG} times.")

    while wrong < MAX_WRONG:
        print(STAGES[wrong])
        print("\nWord:", show_word(word, guessed))
        print("Guessed:", " ".join(sorted(guessed)) or "-")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed:
            print(f"You already guessed '{guess}'.")
            continue

        guessed.append(guess)

        if guess in word:
            print(f"Good one! '{guess}' is in the word.")
            if all(letter in guessed for letter in word):
                print("\nWord:", show_word(word, guessed))
                print(f"\nYou won! The word was '{word}'.")
                return
        else:
            wrong += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(STAGES[MAX_WRONG])
    print(f"\nGame over! The word was '{word}'.")


def main():
    while True:
        play_round()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
