#Project : Classic Snake Game
#Author : Hussain
#Date: 30/08/2023

#Rules of Game
# The player controls a snake that moves around the screen, trying to eat food while avoiding obstacles or running into its own tail. 
# The snake grows longer each time it eats food. 
# The player loses if the snake runs into an obstacle or its own tail.
# The player can control the direction the snake moves using arrow keys or a controller. 


#Import Files
from tkinter import *
import random

#Intialising width of the screen
WIDTH = 500
# Intialising height of the screen
HEIGHT = 500
# Intialising speed of the snake
SPEED = 200
# Intialising space of the screen
SPACE_SIZE = 20
# Intialising body's length of the snake
BODY_SIZE = 2
# Intialising color of the snake 
SNAKE = "#00FF00"
# Intialising color of the food
FOOD = "#ff0000"
# Intialising backgroud color
BACKGROUND = "#ffffff"


#Snake Class
class Snake:

    def __init__(self):
        self.body_size = BODY_SIZE
        self.coordinates = []
        self.squares = []

        for i in range(0, BODY_SIZE):
            self.coordinates.append([0,0])

        for x, y in self.coordinates:
            square = canvas.create_rectangle(
                x, y, x + SPACE_SIZE, y + SPACE_SIZE,
                fill= SNAKE, tag="snake"
            )
            self.squares.append(square) 


# Food Class
class Food:

    def __init__(self):

        # Generating food randomly anywhere in the game
        x = random.randint(0, 
                           (WIDTH/SPACE_SIZE)-1) * SPACE_SIZE
        y = random.randint(0, 
                           (HEIGHT/SPACE_SIZE)-1) * SPACE_SIZE 
        
        self.coordinates = [x,y]

        #Giving shape of the food
        canvas.create_oval(x, y, x + SPACE_SIZE, y +
                           SPACE_SIZE, fill=FOOD, 
                           tag="food")

# next_turn function
def next_turn(snake, food):

    # check the position of the snake's head
    x, y = snake.coordinates[0]

    if direction == "up":
        y-= SPACE_SIZE
    elif direction == "down":
        y+= SPACE_SIZE
    elif direction == "left":
        x-= SPACE_SIZE
    elif direction == "right":
        x+= SPACE_SIZE

    snake.coordinates.insert(0, (x,y))
    square = canvas.create_rectangle(
        x, y, x+ SPACE_SIZE, y+SPACE_SIZE, fill= SNAKE
    )
    snake.squares.insert(0, square)
    
    if  x == food.coordinates[0] and y == food.coordinates[1]:
        global score
        score += 1
        label.config(text= "Points:{}".format(score))
        canvas.delete("food")
        food = Food()
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]
    
    # if collision of the snake happens then
    # game over function is called
    if check_collisions(snake):
        game_over()
    else:
        window.after(SPEED, next_turn, snake, food)

# Function to control direction of snake

def change_direction(new_direction):
    global direction

    if new_direction == 'left': 
        if direction != 'right':
            direction = new_direction
    elif new_direction == 'right': 
        if direction != 'left':
            direction = new_direction
    elif new_direction == 'up':
        if direction != 'down':
            direction = new_direction
    elif new_direction == 'down':
        if direction != 'up':
            direction = new_direction 


# Function to check snake's collision and position

def check_collisions(snake):
    # Taking the coordinates of the snake head
    x, y = snake.coordinates[0]

    # The function return true if the collision occurs
    if x<0 or x>= WIDTH:
        return True
    elif y< 0 or y >= HEIGHT:
        return True
    
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True
    return False

# Main Method: The method that controls everything

def game_over():
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width()/2,
                       canvas.winfo_height()/2,
                       font=('consolas', 70),
                       text="GAME OVER",
                       fill="red", 
                       tag="gameover")
# Giving Title to the gaming window

window = Tk()
window.title("Snake game: Designed by Hussain")

score = 0
direction = 'down'

# Display of points scored in the game
label = Label(window, text="Points:{}".format(score),
              font=('consolas', 20),)
label.pack()
canvas = Canvas(window, bg = BACKGROUND,
                height=HEIGHT, width= WIDTH)
canvas.pack()

window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width/2) - (window_width/2))
y = int((screen_height/2) - (window_height/2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")

window.bind('<Left>',
            lambda event: change_direction('left'))
window.bind('<Right>',
            lambda event: change_direction('right'))
window.bind('<Up>',
            lambda event: change_direction('up'))
window.bind('<Down>',
            lambda event: change_direction('down'))

snake = Snake()
food = Food()
next_turn(snake,food)
window.mainloop()