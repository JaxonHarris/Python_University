# Just for fun 6: a bar chart of your week
# Uses: lists, for loops and len() (Lesson 007).
#
# Put a number for each day in hours (for example, hours of sleep or
# minutes of exercise divided by 10). The program draws a bar for each.

import canvas

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
hours = [7, 6, 8, 5, 7, 9, 10]

canvas.size(width=400, height=300)
canvas.clear(color="white")
canvas.text(10, 25, "My week", color="black", size=18)

x = 20
total = 0
for h in hours:
    total = total + h
    bar = h * 20                        # 20 pixels for each hour
    canvas.rect(x, 260 - bar, 40, bar, color="steelblue")
    x = x + 52

x = 25
for day in days:
    canvas.text(x, 285, day, color="black", size=14)
    x = x + 52

print("Days:", len(days), "Total hours:", total)

# Try this: change the numbers in hours to your own week.
# Can you make bars over 8 hours a different color? (Hint: an if inside the loop.)
