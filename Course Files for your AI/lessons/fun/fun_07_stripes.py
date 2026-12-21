# Just for fun 7: rainbow patterns
# Uses: for loops and range() (Lesson 008).

import canvas

canvas.size(width=400, height=300)
canvas.clear(color="black")

colors = ["red", "orange", "yellow", "green", "blue", "purple"]

# Six stripes, one per color. i goes 0, 1, 2, 3, 4, 5.
for i in range(len(colors)):
    canvas.rect(0, i * 25, 400, 25, color=colors[i])

# A row of circles along the bottom, every 40 pixels.
for x in range(20, 400, 40):
    canvas.circle(x, 230, 15, color="white")

# Rings that get smaller: radius 60, 50, 40, 30, 20, 10.
for r in range(60, 0, -10):
    if r % 20 == 0:
        canvas.circle(330, 230, r, color="hotpink")
    else:
        canvas.circle(330, 230, r, color="white")

# Try this: change the step in range(20, 400, 40) to 25.
# What happens if you add more colors to the list?
