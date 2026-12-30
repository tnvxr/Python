#this is number guessing game
import random


def play_guessing_game(low: int = 1, high: int = 100) -> None:
    secret = random.randint(low, high)
    attempts = 0

    print(f"I'm thinking of a number between {low} and {high}.")

    while True:
        raw_guess = input("Your guess (or 'q' to quit): ").strip().lower()
        if raw_guess == "q":
            print(f"Game ended. The number was {secret}.")
            return

        try:
            guess = int(raw_guess)
        except ValueError:
            print("Enter a valid whole number.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"Nice! You got it in {attempts} {'try' if attempts == 1 else 'tries'}.")
            return


if __name__ == "__main__":
    play_guessing_game()