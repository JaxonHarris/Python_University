"""HW-003 | Private instructor reference for the Week 2 starter."""


def task_1(score=82):
    if score >= 90:
        print("A")
    elif score >= 80:
        print("B")
    else:
        print("C")


def task_2():
    x = 1
    print(1 <= x <= 10)
    x = 11
    print(1 <= x <= 10)


def task_3():
    has_pass = True
    has_host = False
    print(has_pass or has_host)
    has_pass = False
    has_host = True
    print(has_pass or has_host)
    has_host = False
    print(has_pass or has_host)


def task_4():
    approved = True
    locked = False
    print(approved and not locked)
    locked = True
    print(not (approved and not locked))


def task_5(name=""):
    if name:
        print(name[0])
    else:
        print("no name")


def task_6():
    text = input()
    runs = 0
    while not text.isdigit():
        runs += 1
        text = input()
    print(runs)
    print(int(text))


if __name__ == "__main__":
    task_1()
    task_1(95)
    task_2()
    task_3()
    task_4()
    task_5()
    task_6()
