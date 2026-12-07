# Guessing game
# Lesson 3 - Python Quest

import random

secret = random.randint(1, 100)

count = 0
while True:
    ask_guess = int(input("Guess a number: "))
    count = count + 1

    if ask_guess > secret:
        print("WRONG try again! HINT: TOO HIGH")
    elif ask_guess < secret:
        print("WRONG try again! HINT: TOO LOW")
    else:
        print(f"YOU GOT IT! THE GUESS NUMBER WAS {secret}! TRIES: {count}")
        break
