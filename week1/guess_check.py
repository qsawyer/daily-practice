secret = 7
guess = int(input("guess the secret number: "))
while guess != secret:
    if secret > guess:
        print("Too low, guess again.")
    else:
        print("Too high, guess again.")
    guess = int(input("guess the secret number: "))

print("Got it!")
