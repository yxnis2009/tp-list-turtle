import turtle
t = turtle.Turtle()

t.shape("turtle")

t.speed(5)

colors = (["blue", "red", "black", "yellow", "orange", "green"])

for x in range(6):
    t.pencolor(colors[x])

    t.pensize(int(input("ENTER A PENSIZE FOR EACH SIDE: ")))

    t.forward(200)

    t.right(60)

turtle.done()


