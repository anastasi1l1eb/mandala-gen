import turtle
import random
import math

def draw_petal(t, radius, angle_step, color1, color2):
    t.color(color1)
    t.begin_fill()
    for _ in range(2):
        t.circle(radius, angle_step)
        t.left(180 - angle_step)
    t.end_fill()
    t.color(color2)

def draw_mandala(t, center_x, center_y, petals, radius, symmetry):
    t.penup()
    t.goto(center_x, center_y)
    t.pendown()
    
    colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FECA57", "#DDA0DD", "#98D8C8", "#F7DC6F"]
    
    for i in range(symmetry):
        angle = i * 360 / symmetry
        t.setheading(angle)
        t.penup()
        t.forward(radius)
        t.pendown()
        
        color1 = random.choice(colors)
        color2 = random.choice([c for c in colors if c != color1])
        
        draw_petal(t, radius // 3, 60 + random.randint(-20, 20), color1, color2)
        t.penup()
        t.backward(radius)
        t.pendown()

def setup_turtle():
    screen = turtle.Screen()
    screen.bgcolor("#1a1a1a")
    screen.title("Генератор мандалы")
    t = turtle.Turtle()
    t.speed(0)
    t.width(2)
    return t, screen

def main():
    print("Генератор мандалы")
    try:
        symmetry = int(input("Симметрия (6-18): ") or "12")
        symmetry = max(6, min(18, symmetry))
        petals = int(input("Количество лепестков (20-100): ") or "60")
        petals = max(20, min(100, petals))
    except:
        symmetry, petals = 12, 60
    
    radius = 150
    t, screen = setup_turtle()
    draw_mandala(t, 0, 0, petals, radius, symmetry)
    
    t.penup()
    t.goto(0, -radius - 50)
    t.pendown()
    t.color("#FFFFFF")
    t.write("Мандала", align="center", font=("Arial", 16, "bold"))
    
    print("Мандала готова! Нажмите Enter для выхода.")
    input()
    screen.bye()

if __name__ == "__main__":
    main()
