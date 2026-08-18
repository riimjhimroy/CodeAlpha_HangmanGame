import random

def hangman():
    words = ['python', 'codealpha', 'internship', 'developer', 'script']
    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("=== Welcome to Hangman Game ===")

    while attempts > 0:
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print(f"\nWord: {display_word.strip()}")
        print(f"Remaining attempts: {attempts}")

        if "_" not in display_word:
            print("\nCongratulations! You guessed the word correctly!")
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            attempts -= 1
            print(f"Wrong guess! '{guess}' is not in the word.")
        else:
            print(f"Good job! '{guess}' is in the word.")

    if attempts == 0:
        print(f"\nGame Over! The correct word was: {word}")

if __name__ == "__main__":
    hangman()