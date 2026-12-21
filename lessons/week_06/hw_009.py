# HW-009 | Meridian Library busy branches | 30 minutes, open-book
# Due Thu Jan 14, 2027 by 11:59 p.m. CT. Work in a copy.
# A batch can contain zero loans. Preserve every branch that reported.
batches = [("Oak", 4), ("Lake", 0), ("Oak", 3), ("Elm", 7), ("Lake", 1)]


def total_by_site(rows):
    # TODO 1 (9 min) Return a new dictionary of total loans by branch.
    # Use a loop with .get(). Leave the original pairs untouched.
    return {}


def busy_sites(totals, minimum):
    # TODO 2 (6 min) Return a list comprehension of branch names whose
    # totals meet or exceed minimum, in first reporting order.
    return []


def below_target(totals, minimum):
    # TODO 3 (6 min) Use a dictionary comprehension to return all sites
    # below minimum, each mapped to how many more loans would reach it.
    return {}


# TODO 4 (9 min) Call all three functions. Print the totals, busy names
# and shortfalls for a minimum of 7. Check that no branch is in both
# groups. In comments record predictions and observations for a zero-only
# batch, a site exactly on target and an empty list. Explain why a
# dictionary comprehension over the original pairs could lose loans.
#
# Credit /20: totals 6, list filter 4, shortfalls 4, linked calls and
# checks 4, explanation 2. Submit your copy as submissions/hw_009/hw_009.py.
