import random

answer = "y"
while answer.strip().lower() == "y":
    guesses = 1
    secret = random.randint(1, 100)
    guess = int(input("Guess the secret number from 1 to 100: "))
    while guess != secret and guesses < 7:
        if secret > guess:
            print("Too low, guess again.")
        else:
            print("Too high, guess again.")
        guess = int(input("Guess the secret number from 1 to 100: "))
        guesses += 1
    if guess == secret:
        print(f"Got it in {guesses} guesses!")
    else:
        print(f"Out of guesses! It was {secret}.")
    answer = input("Would you like to play again? (y/n): ")

print("Thank you for playing!")