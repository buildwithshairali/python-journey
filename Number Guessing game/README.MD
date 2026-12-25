# Number Guessing Game

A simple terminal game written in Python. The computer picks a secret number between 1 and 100, and you try to guess it. After each guess the game tells you if you are too high or too low, and at the end it shows how many tries you took.

This is my first mini project while learning Python for AI Engineering.

## How to run

You need Python 3 installed.

```
python guessing_game.py
```

## How to play

1. Run the program.
2. Type a whole number between 1 and 100 and press Enter.
3. The game says "too low" or "too high" until you find the number.
4. If you type something that is not a number, the game asks again instead of crashing.

## Example game

Paste a real game from your terminal here, for example:

```
Enter your guess: 50
Too low
Enter your guess: 75
Too high
Enter your guess: 62
Correct! You got it in 3 tries.
```

## What I learned

- Using a while loop to keep the game running until the player wins
- Handling bad input with try and except so the program does not crash
- Making random numbers with the random module
- Comparing values with if, elif and else
- Splitting code into small functions

## Possible improvements

- Limit the number of tries
- Add a play again option
- Let the player choose the number range