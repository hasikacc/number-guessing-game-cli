"""
TO DO: Update the docstrings.
"""

import random
import sys

diff_chances = {1: 10, 2: 5, 3: 3}
diff_level = {1: "Easy", 2: "Medium", 3: "Hard"}


def check_number(rand_num, guess, i=None):
    if guess > rand_num:
        print(f"Incorrect! The number is less than {guess}.")
    else:
        print(f"Incorrect! The number is greater than {guess}.")

    if i:
        print(f"The correct number is {rand_num}")


def main():
    while True:
        print("Welcome to the Number Guessing Game!")
        print("I'm thinking of a number between 1 and 100.\nYou have 5 \
            chances to guess the number.\n")
        print("Please select the difficulty:\n1. Easy (10 chances)\n2. Medium \
            (5 chances)\n3. Hard (3 chances)\n")

        while True:
            try:
                choice = int(input("Enter your choice: "))
                if choice not in diff_level.keys():
                    raise Exception("Invalid Option. Choose between \
                        1, 2 or 3.")
                else:
                    print(f"Great! You have selected the {diff_level[choice]} \
                        difficulty level.\nLet\'s start the game!")
                    break
            except ValueError:
                print("Please enter a valid difficulty level.")
            except Exception:
                print("Please enter a valid difficulty level.")

        random_num = random.randint(1, 100)

        for i in range(diff_chances[choice]):
            while True:
                try:
                    num = int(input("Enter your guess: "))
                    break
                except ValueError:
                    print("Invalid guess. Type a number next time.")

            if num == random_num:
                print(f"Congratulations! You guessed the correct number in \
                    {i} attempts.")
                break
            elif i == diff_chances[choice] - 1:
                check_number(random_num, num, True)
            else:
                check_number(random_num, num)

        confirm = input("Do you want to play again?(Y/N) ")
        if confirm != "Y":
            sys.exit(0)


if __name__ == "__main__":
    main()
