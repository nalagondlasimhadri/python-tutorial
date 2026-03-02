name = input("Enter your name: ")
print("Hi", name, "let's play Cows and Bulls game!")

import random

# Generate a random 3-digit non-negative number (100–999)
num = random.randint(100, 999)
num = 122
str_num = str(num)

print("I'm thinking of a 3-digit number.")
print("You have a maximum of 3 attempts to guess it!")

max_attempts = 3
attempt = 1

while attempt <= max_attempts:
    print("\nAttempt", attempt)
    guess_input = input("Enter your 3-digit guess: ")

    # Basic validation: must be 3 digits and numeric
    if not guess_input.isdigit() or len(guess_input) != 3:
        print("Please enter a valid 3-digit number.")
        continue

    # Convert to digits
    guess_digits = [int(d) for d in guess_input]
    target_digits = [int(d) for d in str_num]

    # Count bulls and cows
    bulls = 0
    cows = 0
    for i in range(3):
        if guess_digits[i] == target_digits[i]:
            bulls += 1
        elif guess_digits[i] in target_digits:
            cows += 1

    # print("Digits of secret number:", target_digits)
    print("Your guess:", guess_digits)
    print("Bulls:", bulls, "Cows:", cows)
    print("well Done","Try again!")

    # Check win condition
    if bulls == 3:
        print("\n🎊 Congratulations,", name + "! You guessed it right!")
        print("The number was:", num)
        break

    attempt += 1

else:
    # This runs only if the loop ended (no break, i.e., 10 attempts used)
    print("\n😓 You used all 10 attempts.")
    print("The correct number was:", num)

print("Thanks for playing,", name + "!")

while True:
    replay = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if replay in ["yes", "y"]:
        # Reset game state for replay
        import random
        num = random.randint(100, 999)
        num = 125
        str_num = str(num)
        attempt = 1
        while attempt <= max_attempts:
            print("\nAttempt", attempt)
            guess_input = input("Enter your 3-digit guess: ")

            # Basic validation: must be 3 digits and numeric
            if not guess_input.isdigit() or len(guess_input) != 3:
                print("Please enter a valid 3-digit number.")
                continue

            # Convert to digits
            guess_digits = [int(d) for d in guess_input]
            target_digits = [int(d) for d in str_num]

            # Count bulls and cows
            bulls = 0
            cows = 0
            for i in range(3):
                if guess_digits[i] == target_digits[i]:
                    bulls += 1
                elif guess_digits[i] in target_digits:
                    cows += 1

            # print("Digits of secret number:", target_digits)
            print("Your guess:", guess_digits)
            print("Bulls:", bulls, "Cows:", cows)
            print("well Done","Try again!")

            # Check win condition
            if bulls == 3:
                print("\n🎊 Congratulations,", name + "! You guessed it right!")
                print("The number was:", num)
                break

            attempt += 1

        else:
            # This runs only if the loop ended (no break, i.e., max_attempts used)
            print("\n😓 You used all", max_attempts, "attempts.")
            print("The correct number was:", num)

    elif replay in ["no", "n"]:
        print("Goodbye, see you next time!")
        break
    else:
        print("Please enter 'yes' or 'no'.")