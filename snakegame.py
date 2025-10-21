from turtle import *
from random import randrange
from freegames import square, vector

# Initialize variables
food = vector(0, 0)
snake = [vector(10, 0)]
aim = vector(0, -10)
score = 0
high_score = 0
game_over = False  # Track game state

# Play area boundaries
X_MIN, X_MAX = -200, 190
Y_MIN, Y_MAX = -200, 190

# Change direction of snake
def change(x, y):
    if game_over:
        return
    if (aim.x + x != 0) or (aim.y + y != 0):
        aim.x = x
        aim.y = y

# Check if head is inside play area
def inside(head):
    return X_MIN < head.x < X_MAX and Y_MIN < head.y < Y_MAX

# Draw play area outline
def draw_play_area():
    penup()
    goto(X_MIN, Y_MIN)
    color('black')
    width(3)
    pendown()
    for _ in range(2):
        forward(X_MAX - X_MIN)
        left(90)
        forward(Y_MAX - Y_MIN)
        left(90)
    penup()
    width(1)

# Draw score at top of screen
def draw_score():
    penup()
    goto(0, 210)
    color('black')
    write(f"Score: {score}    High Score: {high_score}", align='center', font=('Arial', 16, 'bold'))
    pendown()

# Display Game Over message
def show_game_over():
    clear()
    draw_play_area()  # Keep the outline visible
    penup()
    goto(0, 0)
    color('red')
    write("GAME OVER", align='center', font=('Arial', 28, 'bold'))
    goto(0, -40)
    color('black')
    write(f"Final Score: {score}", align='center', font=('Arial', 16, 'normal'))
    goto(0, -70)
    write(f"High Score: {high_score}", align='center', font=('Arial', 16, 'normal'))
    goto(0, -110)
    color('blue')
    write("Press SPACE to Play Again", align='center', font=('Arial', 14, 'italic'))
    pendown()
    update()

# Reset and start game again
def reset_game():
    global snake, food, aim, score, game_over
    clear()
    snake = [vector(10, 0)]
    aim = vector(0, -10)
    food.x = randrange(-15, 15) * 10
    food.y = randrange(-15, 15) * 10
    score = 0
    game_over = False
    move()

# Move snake each frame
def move():
    global score, high_score, game_over

    if game_over:
        return

    head = snake[-1].copy()
    head.move(aim)

    # Game over conditions
    if not inside(head) or head in snake:
        game_over = True
        show_game_over()
        return

    snake.append(head)

    # Eat food
    if head == food:
        score += 1
        if score > high_score:
            high_score = score
        food.x = randrange(-15, 15) * 10
        food.y = randrange(-15, 15) * 10
    else:
        snake.pop(0)

    # Draw everything
    clear()
    draw_play_area()
    draw_score()
    for body in snake:
        square(body.x, body.y, 9, 'green')
    square(food.x, food.y, 9, 'red')
    update()

    ontimer(move, 100)

# Setup screen and controls
setup(420, 450)
hideturtle()
tracer(False)
listen()

# Controls
onkey(lambda: change(10, 0), 'Right')
onkey(lambda: change(-10, 0), 'Left')
onkey(lambda: change(0, 10), 'Up')
onkey(lambda: change(0, -10), 'Down')
onkey(reset_game, 'space')  # Press SPACE to restart game after Game Over

# Start game
move()
done()
