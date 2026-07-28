# Hangman Game

A classic text-based Hangman game implemented in Python using only the standard library.

## Project Overview

This is a simple, beginner-friendly implementation of the Hangman word-guessing game that runs entirely in the terminal/console. The game randomly selects a word from a predefined list and challenges the player to guess the word letter by letter before running out of attempts.

## Features

- Random word selection from a predefined list of 5 programming languages
- Input validation (only single alphabetic characters accepted)
- Tracking of correct and incorrect guesses
- Display of remaining attempts and previously guessed letters
- Win/lose conditions with appropriate messages
- Option to play again after each game
- Clean, modular code with separate functions for each game component

## Technologies Used

- Python 3.x (Standard Library only)
  - `random` module for word selection
  - No external dependencies required

## Project Structure

```
hangman.py      # Main game script
README.md       # This file
```

## Installation

No installation required beyond having Python installed on your system.

1. Ensure you have Python 3.x installed (https://www.python.org/downloads/)
2. Save the `hangman.py` file to your desired location
3. (Optional) Save this README.md in the same directory

## How to Run

Open a terminal/command prompt, navigate to the directory containing `hangman.py`, and run:

```bash
python hangman.py
```

## Gameplay Instructions

1. The game will display a welcome message and the initial state of the word (shown as underscores)
2. Enter a single letter when prompted
3. The game will validate your input:
   - Only single alphabetic characters are accepted
   - Repeated guesses are not allowed
   - Numbers, symbols, or multiple characters will be rejected
4. After each guess:
   - Correct guesses will reveal the letter in the word
   - Incorrect guesses will reduce your remaining attempts
5. You have 6 incorrect guesses before losing the game
6. The game ends when you either:
   - Guess all the letters in the word (You Win!)
   - Exhaust all 6 incorrect guesses (Game Over)
7. After each game, you'll be asked if you want to play again

## Example Gameplay

```
Welcome to Hangman!
===== HANGMAN =====

Word: _ _ _ _ _

Remaining attempts: 6
Guessed letters: None

Enter a letter: p

Correct!

Word: p _ _ _ _

Remaining attempts: 6
Guessed letters: p

Enter a letter: y

Correct!

Word: p y _ _ _

Remaining attempts: 6
Guessed letters: p, y

Enter a letter: t

Correct!

Word: p y t _ _

Remaining attempts: 6
Guessed letters: p, y, t

Enter a letter: h

Correct!

Word: p y t h _ _

Remaining attempts: 6
Guessed letters: p, y, t, h

Enter a letter: o

Correct!

Word: p y t h o _

Remaining attempts: 6
Guessed letters: p, y, t, h, o

Enter a letter: n

Correct!

Congratulations! You guessed the word: python

Do you want to play again? (Y/N): y
```

## Future Improvements

Potential enhancements for future versions:

- Expand the word list with more categories (animals, countries, etc.)
- Add difficulty levels (easy, medium, hard) with varying word lengths and attempt counts
- Implement a scoring system based on speed and accuracy
- Add hints or category information for each word
- Improve the visual display with ASCII art hangman stages
- Save high scores to a local file
- Add support for multiplayer mode

## License

This project is open source and available under the [MIT License](https://opensource.org/licenses/MIT).

---

Enjoy playing Hangman! 🎮
