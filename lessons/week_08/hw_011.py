# HW-011 | Two views of one queue | Fri Jan 22, 2027 by 11:59 p.m. CT
# Open-book, 30 minutes. Work in a copy. Data is synthetic.
# Each pair holds a ticket ID and waiting days in arrival order.
requests = [("Z2", 3), ("P7", 5), ("A1", 3), ("B4", 1)]


def wait_key(request):
    # TODO 1 (4 min) Return just the number of days.
    return None


def service_view(rows):
    # TODO 2 (7 min) Return a new list ordered by longest wait first.
    # Pass your named key function. Preserve arrival order for ties.
    return None


def initial_wait(days, n):
    # TODO 3 (10 min) Recursively return the sum of the first n entries
    # in a short list of daily wait amounts. Assume 0 <= n <= len(days).
    # Use a base case and reduce n by one. Do not slice or use sum().
    return None


# TODO 4 (9 min) Print the original queue and service view. Extract a list
# of waiting days from the service view. Print initial_wait for n = 0,
# n = 2 and the full length. Verify that the original order survived.
# In comments, record a prediction and observation for an all-tied list
# whose IDs arrive in mixed order (Z, A, M). Explain which change
# to the sort key would incorrectly reorder those tickets.
#
# Credit /20: key 3, stable nonmutating order 5, recursion 6,
# calls and checks 4, explanation 2.
# Submit as submissions/hw_011/hw_011.py.
