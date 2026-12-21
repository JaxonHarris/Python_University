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
# TODO ANSWER: replace each ... with the band you predict, in quotes,
# for example "Family".

# PREDICTIONS is a dictionary, which you'll meet properly in Lesson 009.
# Each line pairs a question (left of the colon) with your answer
# (right of the colon). Only replace the ... after each colon.
PREDICTIONS = {
    0: ...,
    12: ...,
    13: ...,
    17: ...,
    18: ...,
    120: ...,
}


# =====================================================================
# PART 2 · VALIDATE (20–30 min)
# Ask for an age with input(). If the entry is empty, is not made of
# digits, or is outside 0–120, print a helpful message and ask again.
# Only convert the text to an integer once it passes the digit check.
# A rejected entry must never produce a screening band.
# TODO YOUR CODE: write the input loop below this line.


# =====================================================================
# PART 3 · DECIDE (10–15 min)
# After validation, use one if/elif/else chain. Print exactly one band
# for the accepted age, then finish.
# TODO YOUR CODE: write the if/elif/else chain below this line.


# =====================================================================
# PART 4 · CHECK (15–20 min)
# Run your program for each of the six ages in Part 1 and compare.
# Then make ONE run that enters, in order: a blank entry, abc, -1, 121
# and finally 13. Finally run it once with 18 on its own.
# TODO ANSWER: record what happened.

RETRIES = ...      # how many retry messages the blank/abc/-1/121/13 run printed
FINAL_BAND = ""    # the band that run printed at the end
BAND_FOR_18 = ""   # the band printed when you entered 18

# Did all six ages match your predictions? If one differed, say which
# one and what you changed.
COMPARISON = """

"""


# =====================================================================
# PART 5 · REFLECT (5–10 min)
# TODO ANSWER: in 3 to 5 sentences, explain one difficult case and how
# you verified the fix.

REFLECTION = """

"""


# Rubric /10: runnable program 1, safe conversion 2, range and retry 2,
# correct band boundaries 3, recorded evidence and reflection 2.
# Submit your copy as submissions/lab_week_02/lab_week_02.py.
