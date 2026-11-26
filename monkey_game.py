import turtle
import random

# --- Screen Setup ---
screen = turtle.Screen()
screen.title("Monkey Banana Catcher")
screen.bgcolor("#87CEEB")
screen.setup(width=600, height=600)
screen.tracer(0)

# --- Game Variables ---
score = 0
lives = 3
game_over = False

# --- Ground ---
ground = turtle.Turtle()
ground.shape("square")
ground.color("#228B22")
ground.shapesize(stretch_wid=3, stretch_len=30)
ground.penup()
ground.goto(0, -270)

# --- Player (Monkey) ---
monkey = turtle.Turtle()
monkey.shape("circle")
monkey.color("#8B4513")
monkey.shapesize(stretch_wid=2, stretch_len=2)
monkey.penup()
monkey.goto(0, -220)
monkey_speed = 35

# --- Banana ---
banana = turtle.Turtle()
banana.shape("triangle")
banana.color("#FFD700")
banana.shapesize(stretch_wid=1.2, stretch_len=1.8)
banana.setheading(90)
banana.penup()
banana.goto(random.randint(-260, 260), 260)
banana_speed = 3.5

# --- Rock (Obstacle) ---
rock = turtle.Turtle()
rock.shape("square")
rock.color("#696969")
rock.shapesize(stretch_wid=1.5, stretch_len=1.5)
rock.penup()
rock.goto(random.randint(-260, 260), 350)
rock_speed = 4.0

# --- Scoreboard ---
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("black")
pen.goto(0, 260)

def update_hud():
    pen.clear()
    pen.write(f"Score: {score}   Lives: {lives}", align="center", font=("Courier", 18, "bold"))

update_hud()

# --- Controls ---
def move_left():
    if not game_over:
        x = monkey.xcor() - monkey_speed
        if x > -270:
            monkey.setx(x)

def move_right():
    if not game_over:
        x = monkey.xcor() + monkey_speed
        if x < 270:
            monkey.setx(x)

def restart_game():
    global score, lives, game_over, banana_speed, rock_speed
    if game_over:
        score = 0
        lives = 3
        banana_speed = 3.5
        rock_speed = 4.0
        game_over = False
        monkey.goto(0, -220)
        banana.goto(random.randint(-260, 260), 280)
        rock.goto(random.randint(-260, 260), 350)
        pen.goto(0, 260)
        update_hud()
        game_loop()

screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(move_left, "a")
screen.onkeypress(move_right, "d")
screen.onkeypress(restart_game, "r")
screen.onkeypress(restart_game, "R")

# --- Main Game Loop ---
def game_loop():
    global score, lives, game_over, banana_speed, rock_speed

    if not game_over:
        banana.sety(banana.ycor() - banana_speed)
        rock.sety(rock.ycor() - rock_speed)

        # Catch Banana
        if monkey.distance(banana) < 35:
            score += 10
            banana_speed += 0.2
            banana.goto(random.randint(-260, 260), 280)
            update_hud()

        # Miss Banana
        if banana.ycor() < -250:
            lives -= 1
            banana.goto(random.randint(-260, 260), 280)
            update_hud()

        # Hit Rock
        if monkey.distance(rock) < 35:
            lives -= 1
            rock.goto(random.randint(-260, 260), 350)
            update_hud()

        # Reset Rock
        if rock.ycor() < -250:
            rock.goto(random.randint(-260, 260), random.randint(300, 450))
            rock_speed += 0.1

        # Check Game Over
        if lives <= 0:
            game_over = True
            pen.goto(0, 0)
            pen.write(f"GAME OVER!\nFinal Score: {score}\n\nPress 'R' to Restart", align="center", font=("Courier", 20, "bold"))

        screen.update()
        screen.ontimer(game_loop, 20)

game_loop()
screen.mainloop()
