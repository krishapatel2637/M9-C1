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
        t.width(i/100 + 1)
        t.forward(i)
        t.left(120)
    t.right(240)
    for x in range(200,0,-1):
        t.pencolor("black")
        t.width(x/100 + 7)
        t.forward(x)
        t.right(120)
screen.mainloop()