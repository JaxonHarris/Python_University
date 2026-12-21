# Just for fun 4: the fortune teller
# Uses: input(), int() and if / elif / else (Lesson 004).

print("Welcome to the fortune teller!")
pick = int(input("Pick a number from 1 to 4: "))

if pick == 1:
    print("You will write a program that works the first time.")
elif pick == 2:
    print("A bug is hiding in your future. You will find it.")
elif pick == 3:
    print("Tomorrow you will learn something surprising.")
elif pick == 4:
    print("Great snacks are coming your way.")
else:
    print("The fortune teller only knows numbers 1 to 4.")

# Try this: add fortunes 5 and 6. Then make the "else" message funnier.
