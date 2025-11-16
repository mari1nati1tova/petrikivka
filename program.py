import turtle
import random
import math

# Кольори петриківки
PETRYKIVKA_COLORS = [
    "#FF69B4", "#FF1493", "#C71585",  # Рожевий
    "#FFD700", "#FFA500", "#FF8C00",  # Жовтий/помаранчевий
    "#228B22", "#32CD32", "#00FF00",  # Зелений
    "#4169E1", "#0000FF", "#00008B"   # Синій
]

def draw_flower(t, x, y, size=30):
    t.penup()
    t.goto(x, y)
    t.pendown()
    colors = random.sample(PETRYKIVKA_COLORS, 3)
    
    # Пелюстки
    for i in range(8):
        t.color(colors[0])
        t.begin_fill()
        t.circle(size, 60)
        t.left(120)
        t.circle(size, 60)
        t.left(120)
        t.end_fill()
        t.left(45)
    
    # Серцевина
    t.color(colors[1])
    t.begin_fill()
    t.circle(size // 3)
    t.end_fill()

def draw_berry(t, x, y, size=8):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("#C71585")
    t.begin_fill()
    t.circle(size)
    t.end_fill()
    # Блиск
    t.color("white")
    t.penup()
    t.goto(x - size//3, y + size//3)
    t.pendown()
    t.begin_fill()
    t.circle(size // 4)
    t.end_fill()

def draw_leaf(t, x, y, size=40):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("#228B22")
    t.begin_fill()
    t.setheading(90)
    t.circle(size, 90)
    t.circle(size//2, 90)
    t.circle(-size//2, 90)
    t.circle(-size, 90)
    t.end_fill()

def draw_petrykivka():
    screen = turtle.Screen()
    screen.setup(800, 600)
    screen.bgcolor("#FFF8DC")
    screen.title("Петриківський розпис")
    
    t = turtle.Turtle()
    t.speed(0)
    t.width(2)
    
    # Квіти
    positions = [(-200, 100), (0, 120), (180, 90), (-100, -50), (100, -40)]
    for x, y in positions:
        draw_flower(t, x, y, random.randint(25, 45))
    
    # Ягоди
    for _ in range(15):
        x = random.randint(-350, 350)
        y = random.randint(-200, 200)
        draw_berry(t, x, y, random.randint(6, 12))
    
    # Листя
    for _ in range(20):
        x = random.randint(-350, 350)
        y = random.randint(-200, 200)
        draw_leaf(t, x, y, random.randint(30, 50))
    
    # Підпис
    t.penup()
    t.goto(0, -250)
    t.color("#C71585")
    t.write("Петриківка — душа України", align="center", font=("Arial", 18, "bold"))
    
    screen.exitonclick()

def main():
    print("Генератор петриківського розпису")
    draw_petrykivka()

if __name__ == "__main__":
    main()
