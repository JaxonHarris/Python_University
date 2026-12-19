# Week 1 | Meridian greenhouse temperature converter
# Sat Dec 26, 2026 before the quiz | 60–90 minutes, flexible, open-book
#
# A fictional greenhouse team records Celsius readings. Build a tool
# that displays a reading in the requested unit. Use a working copy.
# The input guard is provided. You only need to edit the three marked
# calculations, add a print statement and write your observations.
#
# 1. Predict (10–15 min). Make a small table in comments for these
# Celsius readings and requested output units: 0 f, 100 f, -40 f,
# 36.5 c, 0 k. Work out the expected values by hand.
#
# 2. Build (20–30 min). Replace each None with an expression using
# celsius. Keep the indentation. These are the team's conversion rules:
# c keeps the input unchanged, k adds 273.15, f scales by 9/5 then adds 32.

choice = input("Output unit (c, k or f): ")
if choice not in ("c", "k", "f"):
    print("Unknown choice")
else:
    try:
        celsius = float(input("Celsius reading: "))
    except ValueError:
        print("Not a number")
    else:
        if choice == "c":
            result = None  # TODO Celsius
        elif choice == "k":
            result = None  # TODO Kelvin
        else:
            result = None  # TODO Fahrenheit
        # TODO Print the result and chosen unit here at this indentation.

# 3. Check (20–30 min). Run once per prediction. Compare numeric values
# allowing tiny floating-point differences. Try x as a unit and then f
# with cold as the reading. Record each message in a comment. If a
# prediction differs, explain what you changed and check again.
#
# 4. Reflect (10–15 min). In 3–5 sentences of comments, explain one
# tricky step, the evidence you collected and how you resolved it.
# Rubric /10: runnable output 1.5, conversions 3, error observations 2,
# comparison table 1.5, reflection 2.
# Submit your copy as submissions/lab_week_01/lab_week_01.py.
