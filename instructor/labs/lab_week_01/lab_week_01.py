# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
# Week 1 | Meridian greenhouse temperature converter
# Sat Dec 26, 2026 before the quiz | 60–90 minutes, flexible, open-book
#
# A fictional greenhouse team records Celsius readings. Build a tool
# that displays a reading in the requested unit. The input guard is
# provided. You only edit the three marked calculations, add a print
# statement and fill in your answers.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_01/lab_week_01.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_01/check_lab_week_01.py
#      It runs your copy and lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.


# =====================================================================
# PART 1 · PREDICT (10–15 min)
# Before writing any code, work out by hand what the finished tool will
# show for each Celsius reading and output unit below. The team's rules:
#     c  keeps the reading unchanged
#     k  adds 273.15
#     f  multiplies by 9/5, then adds 32
# ANSWER: replace each ... with the number you predict.

PREDICTIONS = {
    "0 f": 32,
    "100 f": 212,
    "-40 f": -40,
    "36.5 c": 36.5,
    "0 k": 273.15,
}


# =====================================================================
# PART 2 · BUILD (20–30 min)
# Replace each None with an expression that uses celsius and the rules
# above. Keep the indentation. Then add one print statement that shows
# the result and the chosen unit, for example 32.0 f.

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
            result = celsius
        elif choice == "k":
            result = celsius + 273.15
        else:
            result = celsius * 9 / 5 + 32
        print(result, choice)


# =====================================================================
# PART 3 · CHECK (20–30 min)
# Run your program once for each prediction:  python3 lab_week_01.py
# Compare each result with your prediction. Tiny differences such as
# 36.50000000000001 are normal floating-point rounding.
# Then make two runs that should fail and copy the exact message each
# one prints.
# ANSWER: fill in the two messages and the comparison note.

BAD_UNIT_MESSAGE = "Unknown choice"# printed when the unit is x
BAD_READING_MESSAGE = "Not a number"# printed for unit f and reading cold

# Did every run match your prediction? If one differed, say which one,
# what you changed (the prediction or the code) and what the rerun showed.
COMPARISON = """
All five runs matched. 0 f printed 32.0 f, 100 f printed 212.0 f and
-40 f printed -40.0 f. 36.5 c printed 36.5 c and 0 k printed 273.15 k.
The program shows floats, so 32 appears as 32.0, which is the same value.
"""


# =====================================================================
# PART 4 · REFLECT (10–15 min)
# ANSWER: in 3 to 5 sentences, explain one tricky step, the
# evidence you collected and how you resolved it.

REFLECTION = """
The Fahrenheit rule was the tricky step because the order of operations
matters. I first wrote celsius * 9 / 5 + 32 and checked it against my
hand prediction of 212 for 100 degrees, and the run printed 212.0 f. The
-40 case was useful evidence because it is the one reading where both
scales agree, so a wrong offset would show up at once. I also confirmed
that x and cold reach the guard messages without crashing.
"""


# Rubric /10: runnable output 1.5, conversions 3, error observations 2,
# comparison table 1.5, reflection 2.
# Submit your copy as submissions/lab_week_01/lab_week_01.py.
