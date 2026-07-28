import random

def choose_word():
    """Select a random word from a predefined list."""
    words = ["python", "java", "javascript", "ruby", "swift"]
    return random.choice(words)

def display_word(word, guessed_letters):
    """Display the word with guessed letters revealed and others as underscores."""
    displayed = []
    for letter in word:
        if letter in guessed_letters:
            displayed.append(letter)
        else:
            displayed.append('_')
    return ' '.join(displayed)

def get_guess(guessed_letters):
    """Get a valid letter guess from the user."""
    while True:
        guess = input("Enter a letter: ").lower()
        if len(guess) != 1:
            print("Please enter a single letter.")
        elif not guess.isalpha():
            print("Please enter a letter (a-z).")
        elif guess in guessed_letters:
            print("You already guessed that letter. Try again.")
        else:
            return guess

def update_game(word, guess, guessed_letters, incorrect_guesses):
    """Update the game state based on the guess."""
    if guess in word:
        print("Correct!")
        guessed_letters.append(guess)
        return incorrect_guesses, True
    else:
        print("Incorrect!")
        guessed_letters.append(guess)
        return incorrect_guesses + 1, False

def play_game():
    """Main game loop."""
    word = choose_word()
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("===== HANGMAN =====")
    while incorrect_guesses < max_attempts:
        print(f"\nWord: {display_word(word, guessed_letters)}")
        print(f"Remaining attempts: {max_attempts - incorrect_guesses}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

        guess = get_guess(guessed_letters)
        incorrect_guesses, correct = update_game(word, guess, guessed_letters, incorrect_guesses)

        # Check if the player has won
        if all(letter in guessed_letters for letter in word):
            print(f"\nCongratulations! You guessed the word: {word}")
            break
    else:
        # This block runs if the loop completed without breaking (i.e., out of attempts)
        print(f"\nSorry, you ran out of attempts. The word was: {word}")

def play_again():
    """Ask the player if they want to play again."""
    while True:
        choice = input("\nDo you want to play again? (Y/N): ").lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("Please enter Y or N.")

def main():
    """Entry point of the program."""
    print("Welcome to Hangman!")
    while True:
        play_game()
        if not play_again():
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()