
import turtle
import random
import math

screen = turtle.Screen()
screen.setup(900, 650)
screen.bgcolor("#08051c")
screen.title("🪔 Happy Diwali 🪔")
screen.tracer(0)

# Main drawing turtle
t = turtle.Turtle()
t.hideturtle()
t.speed(0)

colors = ["red", "orange", "yellow", "cyan",
          "magenta", "white", "lime", "gold"]

# Stars
stars = []
for i in range(70):
    x = random.randint(-440, 440)
    y = random.randint(-300, 300)
    stars.append((x, y))

def draw_stars():
    t.penup()
    for x, y in stars:
        t.goto(x, y)
        t.dot(random.randint(2, 4), "white")

# Firework particles
particles = []

def create_firework():
    x = random.randint(-350, 350)
    y = random.randint(-50, 220)
    color = random.choice(colors)

    for i in range(32):
        angle = math.radians(i * 360 / 32)
        speed = random.uniform(2, 6)
        particles.append([
            x, y,
            math.cos(angle) * speed,
            math.sin(angle) * speed,
            color, 30
        ])

def animate_fireworks():
    t.clear()

    draw_stars()

    for p in particles[:]:
        x, y, dx, dy, color, life = p

        t.penup()
        t.goto(x, y)
        t.dot(5, color)

        p[0] += dx
        p[1] += dy
        p[4] = color
        p[5] -= 1

        if p[5] <= 0:
            particles.remove(p)

    # Diwali greeting
    t.goto(0, 240)
    t.color("gold")
    t.write("HAPPY DIWALI", align="center",
            font=("Arial", 34, "bold"))

    t.goto(0, 205)
    t.color("white")
    t.write("Festival of Lights", align="center",
            font=("Arial", 18, "italic"))

    # Diyas
    for x in [-250, 0, 250]:
        # Bowl
        t.goto(x - 45, -180)
        t.color("orange")
        t.setheading(-60)
        t.pendown()
        t.begin_fill()
        t.circle(45, 120)
        t.left(60)
        t.circle(45, 120)
        t.end_fill()
        t.penup()

        # Flickering flame
        t.goto(x, -130)
        t.dot(random.randint(15, 23), "yellow")
        t.goto(x, -130)
        t.dot(8, "white")

    screen.update()
    screen.ontimer(animate_fireworks, 100)

# Start fireworks
for i in range(5):
    create_firework()

def launch():
    create_firework()
    screen.ontimer(launch, 900)

launch()
animate_fireworks()

turtle.done()
