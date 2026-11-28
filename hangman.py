
import random

WORDS = ["python", "computer", "program", "developer", "keyboard"]

def play_hangman():

    secret_word = random.choice(WORDS)

    guessed_letters = set()
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("\n=== Welcome to Hangman Game ===")
    print("Selected Word:", secret_word)
    print("\nStart guessing the letters!")

    while wrong_guesses < max_wrong_guesses:

        display_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )

        print("\nWord:", display_word)
        print("Wrong guesses remaining:", max_wrong_guesses - wrong_guesses)

        guess = input("Enter one letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")

            # Check whether the complete word is guessed
            if all(letter in guessed_letters for letter in secret_word):
                print("\n================================")
                print("CONGRATULATIONS!")
                print("You guessed the word correctly!")
                print("The word was:", secret_word)
                print("================================")
                return

        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print("\nGAME OVER!")
    print("The correct word was:", secret_word)


# Play again option
while True:

    play_hangman()

    again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if again != "yes":
        print("\nThank you for playing Hangman!")
        break
