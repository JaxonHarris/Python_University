# Just for fun 9: a street of houses, drawn with a function
# Uses: def, parameters and calling a function many times (Lesson 012).

import canvas

def house(x, wall_color, roof_color):
    canvas.rect(x, 170, 70, 70, color=wall_color)                  # walls
    canvas.line(x - 5, 170, x + 35, 130, color=roof_color, width=5)  # roof, left side
    canvas.line(x + 35, 130, x + 75, 170, color=roof_color, width=5) # roof, right side
    canvas.rect(x + 28, 205, 14, 35, color="saddlebrown")          # door

canvas.size(width=400, height=300)
canvas.clear(color="lightblue")
canvas.rect(0, 240, 400, 60, color="seagreen")

colors = ["tomato", "khaki", "plum", "lightgreen"]
x = 15
for c in colors:
    house(x, c, "dimgray")
    x = x + 95

print("Drew", len(colors), "houses.")

# Try this: add a parameter for the door color.
# Or write a function tree(x) and plant a tree between each house.
