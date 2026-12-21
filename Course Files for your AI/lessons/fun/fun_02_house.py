# Just for fun 2: draw a house
# Uses: numbers and math (Lesson 002).
#
# The first line loads the course's drawing tools. You'll learn what
# "import" means later; for now, just keep it at the top.
# The picture appears under the output when the program finishes.
#
# The canvas is 400 wide and 300 tall. x counts pixels from the left
# edge, y counts pixels down from the top edge.
# Writing color="green" inside the brackets names which setting you're
# giving, so the order doesn't matter for it.

import canvas

canvas.size(width=400, height=300)
canvas.clear(color="skyblue")

# The ground: a green rectangle along the bottom.
# rect(x, y, width, height, color)
canvas.rect(0, 240, 400, 60, color="green")

# The walls.
canvas.rect(120, 140, 160, 100, color="tan")

# The roof: three lines make a triangle.
canvas.line(110, 140, 200, 70, color="brown", width=6)
canvas.line(200, 70, 290, 140, color="brown", width=6)
canvas.line(110, 140, 290, 140, color="brown", width=6)

# The door. Its x is worked out with math: the middle of the house is
# 120 + 160 / 2, and the door is 30 wide, so it starts 15 to the left.
canvas.rect(120 + 160 / 2 - 15, 190, 30, 50, color="brown")

# The sun: circle(x, y, radius, color)
canvas.circle(340, 50, 30, color="yellow")

canvas.text(10, 20, "My house", color="black", size=18)

# Try this: add a window, move the sun, or change the colors.
# Colors can be names like "red" or codes like "#ff8800".
