# Just for fun 8: rock, paper, scissors
# Uses: dictionaries, while, break and .get() (Lesson 009).

beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

# The computer's moves, in order. (Later you can make them random.)
computer_moves = ["rock", "paper", "scissors", "paper", "rock"]
turn = 0
wins = 0

print("Type rock, paper or scissors. Type quit to stop.")
while True:
    me = input("Your move: ").strip().lower()
    if me == "quit":
        break
    if me not in beats:
        print("That's not a move. Try rock, paper or scissors.")
        continue
    computer = computer_moves[turn % len(computer_moves)]
    turn = turn + 1
    print("Computer plays", computer)
    if me == computer:
        print("A tie!")
    elif beats[me] == computer:
        print("You win this round!")
        wins = wins + 1
    else:
        print("Computer wins this round.")
print("You won", wins, "of", turn, "rounds.")

# Try this: add "lizard" and "spock" to the game. You'll need to
# change what each move beats.
#
# Want the computer to choose randomly? Put "import random" at the top
# and replace the computer = ... line with:
#     computer = random.choice(["rock", "paper", "scissors"])
