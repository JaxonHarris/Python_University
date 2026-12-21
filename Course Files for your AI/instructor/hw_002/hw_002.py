"""HW-002 | Private instructor reference for the Week 1 starter."""


def task_1():
    miles = 18
    hours = 3
    print(miles / hours)


def task_2():
    price = 7.99
    print(price * 4)
    print(round(price * 4))


def task_3():
    first = "Mira"
    last = "Lane"
    print(first + " " + last)
    print(last + ", " + first)


def task_4():
    x = 10
    y = 3
    print(x / y)
    print(x // y)
    print(x % y)


def task_5():
    a = 1
    b = 2
    temp = a
    a = b
    b = temp
    print(a, b)


def task_6():
    n = 5
    n = n + 5
    m = n
    n = n * 2
    print(n, m)


if __name__ == "__main__":
    task_1()
    task_2()
    task_3()
    task_4()
    task_5()
    task_6()
