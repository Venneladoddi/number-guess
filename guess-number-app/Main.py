import random
import time

def intro():
    print("What is your name?")
    name = input()

    print(f"\nHello {name}, welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 200.\n")

    return name

def play_game(name):
    number = random.randint(1, 200)
    guesses_taken = 0
    max_guesses = 6

    while guesses_taken < max_guesses:

        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 200:
                print("Please enter a number between 1 and 200.\n")
                continue

            guesses_taken += 1

            if guess < number:
                print("Your guess is too low.")

            elif guess > number:
                print("Your guess is too high.")

            else:
                print(f"\nCongratulations {name}!")
                print(f"You guessed the number in {guesses_taken} attempts.")
                return

            print(f"Attempts left: {max_guesses - guesses_taken}\n")

        except ValueError:
            print("Invalid input. Please enter a number.\n")

    print(f"\nSorry {name}, you lost.")
    print(f"The number was {number}.\n")

# Main program
while True:

    player_name = intro()
    play_game(player_name)

    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again not in ["yes", "y"]:
        print("Thanks for playing!")
        break