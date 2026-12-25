import random

def get_guess():
    """Ask the player for a number and keep asking until it is valid."""

    while True:

        text = input("Enter your guess (1-100): ")

        try:
            guess = int(text)

            if guess < 1 or guess > 100:
                print("Please type a number between 1 and 100.")
            else: 

                return guess

        except ValueError:
            print("That is not a number, Try again.")

def play():
    """Run one full game"""
    secret = random.randint(1,100)

    tries = 0
    print("I picked a number between 1 and 100. Can you guess it?")

    while True:
        guess = get_guess()

        tries += 1

        if guess < secret:
            print("Too low. Try a bigger number.")

        elif guess > secret:
            print("Too high. Try a smaller number.")

        else:
            print(f"Correct, you got it in {tries} tries.")

            break

play()