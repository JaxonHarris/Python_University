# Week 1 | Meridian greenhouse temperature converter
# Sat Dec 19, 2026 before the quiz | 60–90 minutes, flexible, open-book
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
# TODO ANSWER: replace each ... with the number you predict.

PREDICTIONS = {
    "0 f": ...,
    "100 f": ...,
    "-40 f": ...,
    "36.5 c": ...,
    "0 k": ...,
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
            result = None  # TODO Celsius
        elif choice == "k":
            result = None  # TODO Kelvin
        else:
            result = None  # TODO Fahrenheit
        # TODO Print the result and chosen unit here at this indentation.


# =====================================================================
# PART 3 · CHECK (20–30 min)
# Run your program once for each prediction:  python3 lab_week_01.py
# Compare each result with your prediction. Tiny differences such as
# 36.50000000000001 are normal floating-point rounding.
# Then make two runs that should fail and copy the exact message each
# one prints.
# TODO ANSWER: fill in the two messages and the comparison note.

BAD_UNIT_MESSAGE = ""      # printed when the unit is x
BAD_READING_MESSAGE = ""   # printed for unit f and reading cold

# Did every run match your prediction? If one differed, say which one,
# what you changed (the prediction or the code) and what the rerun showed.
COMPARISON = """

"""


# =====================================================================
# PART 4 · REFLECT (10–15 min)
# TODO ANSWER: in 3 to 5 sentences, explain one tricky step, the
# evidence you collected and how you resolved it.

REFLECTION = """

"""


# Rubric /10: runnable output 1.5, conversions 3, error observations 2,
# comparison table 1.5, reflection 2.
# Submit your copy as submissions/lab_week_01/lab_week_01.py.
