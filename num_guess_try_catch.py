import random


def main():
    # Generate a random number between 0 and 9
    correct_number = random.randint(0, 9)

    try:
        # Get user's guess
        user_guess_str = input("Guess a number between 0 and 9: ")
        user_guess = int(user_guess_str)

        # Check if the guess is correct
        if user_guess == correct_number:
            print("You guessed correct!")
        else:
            print(f"You guessed wrong. Your correct answer is {correct_number}.")

    except ValueError:
        # Catch any other unexpected errors
        print(f"{user_guess_str} was not a number.")
    finally:
        # This block always executes
        print("Thanks for playing!")


if __name__ == "__main__":
    main()
    
