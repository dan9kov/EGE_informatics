import turtle
import time 
import math
t = turtle.Turtle()
sc = turtle.Screen()
sc.tracer(0)
sc.setworldcoordinates(-200, -200, 400, 400)

t.dot(1)
x, y = 0, 0
t.down()
sm = 0
m = 2

sm += math.gcd(60, 156)
t.goto(x + 60, y + 156)
x += 60
y += 156
sm += math.gcd(140, 153)
t.goto(x + 140, y - 153)
x += 140
y -= 153
sm += math.gcd(abs(71 - x), abs(80 - y))
t.goto(71, 80)
x = 71
y = 80
sm += math.gcd(111, 7)
t.goto(x - 111, y + 7)
x -= 111
y += 77


sm += math.gcd(60, 156)
t.goto(x + 60, y + 156)
x += 60
y += 156
sm += math.gcd(140, 153)
t.goto(x + 140, y - 153)
x += 140
y -= 153
sm += math.gcd(abs(71 - x), abs(80 - y))
t.goto(71, 80)
x = 71
y = 80

t.penup()

for x in range(-200, 400, 5):
    for y in range(-200, 400, 5):
        t.setpos(x, y)
        t.dot(2)

sc.update()
print(sm)
time.sleep(100)