# Pack 8 | Meridian Library reservation desk audit
# Sat Feb 13, 2027 before the quiz | Flexible 60–90 minutes, open-book
#
# The desk serves the longest wait first. Equal waits follow arrival
# order. Each row is (ticket, waiting days, number of books).
# All data is synthetic. Keep the original queue intact for audit.
arrivals = [("R8", 4, 2), ("Z1", 7, 3), ("A3", 7, 1),
            ("F5", 0, 4), ("C6", 4, 2)]


# TODO 1 (10–15 min) Predict the service order in comments. Define a
# named key function. Record a snapshot of arrivals before sorting.
# Create a separate service view, longest wait first. No ticket ID
# tie-breaker. Show both lists of ticket IDs with labels.


def books_recursive(rows, n):
    # TODO 2 (15–20 min) Return the number of BOOKS in the first n
    # service rows. Assume n is an integer from 0 through len(rows).
    # Use the same list for every recursive call. No slicing or sum().
    return None


def books_loop(rows, n):
    # TODO 3 (10–15 min) Calculate the same prefix total independently
    # using a loop. Do not call the recursive implementation here.
    return None


# TODO 4 (15–20 min) For every prefix length from zero through the full
# queue, print n, both totals and whether they agree. Check the first
# two nonempty prefixes by hand as well. A shared mistake can pass an
# agreement check. Verify that the original list equals its snapshot.
#
# TODO 5 (10–20 min) Check an empty queue, one record and three tied
# records in reverse alphabetical ID order. Include a case where the
# last row holds more books than all earlier rows combined. Record
# expected and observed outcomes in comments. Explain why an operator
# might choose the loop for a very long queue. Keep recursive trials small.
#
# Credit /40: correct stable ordering and snapshot 10, recursive 8,
# independent loop 6, complete comparison table and hand checks 8,
# edge evidence and recommendation 8.
# Submit your completed copy and the printed table as Pack 8 lab.
