# Just for fun 3: a face you can move with one variable
# Uses: variables (Lesson 003).
#
# Every part of the face is placed relative to x and y. Change x or y
# and the whole face moves. Change size and it grows or shrinks.

import canvas

canvas.size(width=400, height=300)
canvas.clear(color="white")

x = 200      # the middle of the face, from the left
y = 150      # the middle of the face, from the top
size = 80    # the radius of the head

canvas.circle(x, y, size, color="gold")                              # head
canvas.circle(x - size / 3, y - size / 4, size / 8, color="black")   # left eye
canvas.circle(x + size / 3, y - size / 4, size / 8, color="black")   # right eye
canvas.line(x - size / 3, y + size / 3, x + size / 3, y + size / 3, color="red", width=4)  # mouth

print("Face drawn at", x, y, "with size", size)

# Try this: set x = 100 and run it. Then try size = 40.
# Can you add a nose using x, y and size?
