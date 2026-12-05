"""
Hangman Word Guessing Game (Console)
------------------------------------
- The player guesses a hidden word letter by letter.
- Maximum 6 wrong attempts.
- ASCII gallows art updates after every wrong guess.
- Already guessed letters are tracked, so repeating a letter
  does NOT cost an attempt.

Optional: put the downloaded English words list in the same folder as
'words.txt' (one word per line). If the file is missing, the built-in
word list below is used.
"""

import os
import random

MAX_ATTEMPTS = 6

# Built-in word list (used if words.txt is not found)
DEFAULT_WORDS = [
    "python", "keyboard", "monitor", "program", "variable", "function",
    "internet", "computer", "science", "algorithm", "database", "network",
    "software", "hardware", "browser", "developer", "challenge", "universe",
    "gravity", "einstein", "physics", "library", "student", "teacher",
]

# ASCII art: index = number of wrong guesses (0 to 6)
STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """,
]


def load_words():
    """Load words from words.txt if it exists, otherwise use DEFAULT_WORDS."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.txt")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            words = [w.strip().lower() for w in f if w.strip().isalpha() and len(w.strip()) >= 4]
        if words:
            return words
    return DEFAULT_WORDS


def get_masked_word(secret, guessed):
    """Return the word with unguessed letters hidden, e.g. '_ y _ h o n'."""
    return " ".join(letter if letter in guessed else "_" for letter in secret)


def display_state(secret, guessed, wrong_letters, attempts_left):
    """Print the gallows, the masked word and the guessed letters."""
    print(STAGES[MAX_ATTEMPTS - attempts_left])
    print("Word:", get_masked_word(secret, guessed))
    print("Wrong letters:", " ".join(sorted(wrong_letters)) if wrong_letters else "-")
    print(f"Attempts left: {attempts_left}\n")


def get_guess(already_guessed):
    """Ask the player for one valid letter that was not guessed before."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).")
        elif guess in already_guessed:
            print(f"You already guessed '{guess}'. Try a different letter.")
        else:
            return guess


def show_victory(secret, mistakes):
    print("\n" + "*" * 40)
    print("   CONGRATULATIONS! YOU WON!")
    print(f"   The word was: {secret.upper()}")
    print(f"   Wrong guesses: {mistakes}")
    print("*" * 40)


def show_defeat(secret):
    print(STAGES[MAX_ATTEMPTS])
    print("=" * 40)
    print("   GAME OVER! You ran out of attempts.")
    print(f"   The word was: {secret.upper()}")
    print("=" * 40)


def play_game(words):
    secret = random.choice(words)
    guessed = set()          # all letters tried (correct + wrong)
    wrong_letters = set()    # only wrong letters
    attempts_left = MAX_ATTEMPTS

    print("\n=== HANGMAN ===")
    print(f"Guess the word. You can make {MAX_ATTEMPTS} mistakes.")

    while attempts_left > 0:
        display_state(secret, guessed, wrong_letters, attempts_left)

        # Win check: every letter of the secret has been guessed
        if all(letter in guessed for letter in secret):
            show_victory(secret, len(wrong_letters))
            return

        guess = get_guess(guessed)
        guessed.add(guess)

        if guess in secret:
            print(f"\nGood job! '{guess}' is in the word.")
        else:
            wrong_letters.add(guess)
            attempts_left -= 1
            print(f"\nSorry, '{guess}' is not in the word.")

    # Final check (last guess may have completed the word)
    if all(letter in guessed for letter in secret):
        display_state(secret, guessed, wrong_letters, attempts_left)
        show_victory(secret, len(wrong_letters))
    else:
        show_defeat(secret)


def main():
    words = load_words()
    while True:
        play_game(words)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()