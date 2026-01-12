from turtle import *
screen = Screen()
screen.setup(700,700)
screen.title("My Pattern")
t = Turtle()
screen.bgcolor("black")
colors = ["red","blue","yellow"]
while True:
    for i in range(200):
        t.pencolor(colors[i%3])
        t.width(i/400 + 1)
        t.forward(i)
        t.left(120)
    t.right(240)
    for x in range(200,0,-1):
        t.pencolor("black")
        t.width(i/400 + 7)
        t.forward(i)
        t.right(120)
screen.mainloop()