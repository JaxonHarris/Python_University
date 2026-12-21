# Just for fun 5: guess the number
# Uses: while, input(), int(), if / elif / else (Lesson 006).
#
# The computer thinks of a number and you try to guess it.
# It tells you "higher" or "lower" after each guess.

secret = 37
tries = 0
guess = -1

print("I'm thinking of a number from 1 to 100.")
while guess != secret:
    text = input("Your guess: ")
    if not text.isdigit():
        print("Please type a whole number.")
    else:
        guess = int(text)
        tries = tries + 1
        if guess < secret:
            print("Higher!")
        elif guess > secret:
            print("Lower!")
print("You got it in", tries, "tries!")

# Try this: let a friend set the secret number.
#
# Want a different number every game? Replace the line secret = 37 with
# these two lines. (You'll learn about import later. random.randint(1, 100)
# picks a random whole number from 1 to 100.)
#
#     import random
#     secret = random.randint(1, 100)
