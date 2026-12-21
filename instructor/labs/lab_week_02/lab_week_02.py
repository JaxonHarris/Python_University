# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
# Week 2 | Meridian community cinema
# Sat Jan 2, 2027 before the quiz | 60–90 minutes, flexible, open-book
#
# Build an advisor that prints the highest screening band allowed by
# this fictional cinema. This is a classroom rule for synthetic ages.
# Use only keyboard digits 0–9 for numeric examples.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_02/lab_week_02.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_02/check_lab_week_02.py
#      It runs your copy and lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.


# =====================================================================
# PART 1 · PLAN (10–15 min)
# The cinema's rules:
#     0 through 12    Family
#     13 through 17   Teen
#     18 through 120  Adult
# ANSWER: replace each ... with the band you predict, in quotes,
# for example "Family".

PREDICTIONS = {
    0: "Family",
    12: "Family",
    13: "Teen",
    17: "Teen",
    18: "Adult",
    120: "Adult",
}


# =====================================================================
# PART 2 · VALIDATE (20–30 min)
# Ask for an age with input(). If the entry is empty, is not made of
# digits, or is outside 0–120, print a helpful message and ask again.
# Only convert the text to an integer once it passes the digit check.
# A rejected entry must never produce a screening band.
# YOUR CODE: write the input loop below this line.
text = input("Age (0-120): ")
while not (text.isdigit() and 0 <= int(text) <= 120):
    print("Enter an age from 0 through 120")
    text = input("Age (0-120): ")
age = int(text)


# =====================================================================
# PART 3 · DECIDE (10–15 min)
# After validation, use one if/elif/else chain. Print exactly one band
# for the accepted age, then finish.
# YOUR CODE: write the if/elif/else chain below this line.
if age < 13:
    print("Family")
elif age < 18:
    print("Teen")
else:
    print("Adult")


# =====================================================================
# PART 4 · CHECK (15–20 min)
# Run your program for each of the six ages in Part 1 and compare.
# Then make ONE run that enters, in order: a blank entry, abc, -1, 121
# and finally 13. Finally run it once with 18 on its own.
# ANSWER: record what happened.

RETRIES = 4        # how many retry messages the blank/abc/-1/121/13 run printed
FINAL_BAND = "Teen"  # the band that run printed at the end
BAND_FOR_18 = "Adult"  # the band printed when you entered 18

# Did all six ages match your predictions? If one differed, say which
# one and what you changed.
COMPARISON = """
All six ages matched my predictions: 0 and 12 printed Family, 13 and 17
printed Teen, and 18 and 120 printed Adult. The boundaries 12/13 and
17/18 are where a wrong comparison would show up first.
"""


# =====================================================================
# PART 5 · REFLECT (5–10 min)
# ANSWER: in 3 to 5 sentences, explain one difficult case and how
# you verified the fix.

REFLECTION = """
The difficult case was -1, because int("-1") works but the minus sign is
not a digit, so .isdigit() rejects it before any conversion happens.
Checking isdigit() first also protects int() from blank and abc entries.
I verified the fix with one run of blank, abc, -1, 121 and 13, which
printed four retry messages and then Teen. Running 18 separately confirmed
the Adult boundary.
"""


# Rubric /10: runnable program 1, safe conversion 2, range and retry 2,
# correct band boundaries 3, recorded evidence and reflection 2.
# Submit your copy as submissions/lab_week_02/lab_week_02.py.
