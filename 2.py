# pythagoras_tree_branches.py
import turtle
import math

def branch(t, length, level, angle):
   
    if level == 0:
        return

    t.pendown()
    t.forward(length)

    pos = t.position()
    heading = t.heading()

    t.left(angle)
    branch(t, length * 0.7, level - 1, angle)

    t.penup()
    t.setposition(pos)
    t.setheading(heading)

    t.right(angle)
    branch(t, length * 0.7, level - 1, angle)

    t.penup()
    t.setposition(pos)
    t.setheading(heading)


def main():
    screen = turtle.Screen()
    screen.setup(900, 900)
    t = turtle.Turtle()
    t.speed(0) 
    t.hideturtle()
    t.pensize(2)

    level = int(screen.numinput("Рівень рекурсії", "Введіть рівень (наприклад 8):", default=8, minval=1, maxval=15))
    angle = screen.numinput("Кут", "Введіть градус кута (наприклад 30):", default=30, minval=10, maxval=80)

    t.penup()
    t.setposition(0, -300)
    t.setheading(90) 
    branch(t, 120, level, angle)

    screen.mainloop()


if __name__ == "__main__":
    main()
