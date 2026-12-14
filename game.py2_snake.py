import tkinter as tk     # tkinter lets us draw windows and shapes
import random             # random lets us pick a random spot for the food

# ================================================================
# SETTINGS
# These are just plain variables. Change them to change the game.
# ================================================================

CELL_SIZE = 24            # how big (in pixels) one square of the grid is
COLUMNS = 20               # how many squares wide the board is
ROWS = 15                  # how many squares tall the board is
WIDTH = COLUMNS * CELL_SIZE    # window width in pixels
HEIGHT = ROWS * CELL_SIZE      # window height in pixels
SPEED = 150                 # milliseconds between each move (smaller = faster)


# ================================================================
# GAME STATE
# These variables change while the game is being played.
# ================================================================

snake = []          # list of (x, y) positions. snake[0] is the head.
dx = 1                # movement on the x-axis: 1 = right, -1 = left, 0 = none
dy = 0                # movement on the y-axis: 1 = down,  -1 = up,   0 = none
food_x = 0            # x position of the food
food_y = 0            # y position of the food
score = 0             # current score
is_running = True     # True while the game is being played


# ================================================================
# SETUP FUNCTIONS
# ================================================================

def start_game():
    """Set up (or reset) the snake, food, and score for a new game."""
    global snake, dx, dy, score, is_running

    start_x = COLUMNS // 2     # start roughly in the middle of the board
    start_y = ROWS // 2

    # the snake begins as 3 squares in a row
    snake = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]

    dx = 1                # start moving to the right
    dy = 0
    score = 0
    is_running = True

    pick_new_food_spot()   # place the first piece of food


def pick_new_food_spot():
    """Choose a random square for the food that is not on the snake."""
    global food_x, food_y

    while True:                                   # keep trying until we find a free spot
        test_x = random.randint(0, COLUMNS - 1)     # random column
        test_y = random.randint(0, ROWS - 1)        # random row

        spot_is_free = True                       # assume it's free at first
        for segment in snake:                       # check every part of the snake
            if segment == (test_x, test_y):           # if the spot matches a snake segment...
                spot_is_free = False                    # ...it's not free
                break                                    # stop checking, no need to look further

        if spot_is_free:                           # if we found a free spot...
            food_x = test_x                          # ...save it as the food position
            food_y = test_y
            break                                    # stop the while loop


# ================================================================
# KEYBOARD INPUT
# ================================================================

def key_pressed(event):
    """Called automatically whenever the player presses a key."""
    global dx, dy, is_running

    key = event.keysym    # the name of the key that was pressed, e.g. "Left"

    # We only let the snake turn 90 degrees, never reverse straight into itself.
    # Left/Right is only allowed if the snake is NOT already moving left/right (dx == 0).
    # Up/Down is only allowed if the snake is NOT already moving up/down (dy == 0).

    if key in ("Left", "a") and dx == 0:
        dx = -1
        dy = 0
    elif key in ("Right", "d") and dx == 0:
        dx = 1
        dy = 0
    elif key in ("Up", "w") and dy == 0:
        dx = 0
        dy = -1
    elif key in ("Down", "s") and dy == 0:
        dx = 0
        dy = 1
    elif key == "r" and not is_running:     # only restart if the game has ended
        start_game()


# ================================================================
# GAME LOGIC (what happens every frame)
# ================================================================

def move_snake():
    """Move the snake by one square and check what happens next."""
    global score, is_running

    head_x, head_y = snake[0]        # current head position
    new_x = head_x + dx                # new head x position
    new_y = head_y + dy                # new head y position

    new_x = new_x % COLUMNS            # wrap around left/right edges
    new_y = new_y % ROWS               # wrap around top/bottom edges

    new_head = (new_x, new_y)          # the new head as one (x, y) pair

    # check if the new head hits the snake's own body
    for segment in snake:
        if segment == new_head:
            is_running = False           # stop the game
            return                       # exit the function early, do nothing else

    snake.insert(0, new_head)          # add the new head to the front of the list

    if new_head == (food_x, food_y):   # did the snake reach the food?
        score = score + 1                # increase score
        pick_new_food_spot()             # place new food somewhere else
        # notice: we do NOT remove the tail, so the snake grows by one square
    else:
        snake.pop()                      # remove the last segment (the tail)
        # this keeps the snake the same length when no food was eaten


# ================================================================
# DRAWING (everything the player sees)
# ================================================================

def draw_square(x, y, color):
    """Draw one small square on the canvas at grid position (x, y)."""
    x1 = x * CELL_SIZE          # left edge in pixels
    y1 = y * CELL_SIZE          # top edge in pixels
    x2 = x1 + CELL_SIZE         # right edge in pixels
    y2 = y1 + CELL_SIZE         # bottom edge in pixels
    canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")


def draw_game():
    """Redraw the whole screen: food, snake, and score text."""
    canvas.delete("all")        # erase everything drawn before

    draw_square(food_x, food_y, "red")     # draw the food

    for i in range(len(snake)):             # go through every snake segment
        x, y = snake[i]
        if i == 0:
            draw_square(x, y, "lime")         # head is bright green
        else:
            draw_square(x, y, "green")        # body is darker green

    # show the score in the top-left corner
    canvas.create_text(
        5, 5, anchor="nw", fill="white",
        text="Score: " + str(score),
        font=("Arial", 12, "bold"),
    )

    if not is_running:                      # if the game has ended, show a message
        canvas.create_text(
            WIDTH // 2, HEIGHT // 880,
            text="GAME OVER", fill="white", font=("Arial", 24, "bold"),
        )
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 + 30,
            text="Score: " + str(score), fill="white", font=("Arial", 14),
        )
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 + 55,
            text="Press R to play again", fill="white", font=("Arial", 12),
        )


# ================================================================
# MAIN LOOP
# This function calls itself again and again to keep the game running.
# ================================================================

def game_loop():
    if is_running:            # only move the snake if the game is active
        move_snake()
    draw_game()                # always redraw, even after game over
    root.after(SPEED, game_loop)   # wait, then call this same function again


# ================================================================
# PROGRAM START
# This is where the window is actually created and the game begins.
# ================================================================

root = tk.Tk()                              # create the main window
root.title("Simple Snake Game")             # set the window title

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")   # drawing area
canvas.pack()                               # add the canvas to the window

start_game()                                # set up the first game

root.bind("<Key>", key_pressed)             # listen for keyboard presses

game_loop()          # start the repeating game loop
root.mainloop()       # keep the window open and responsive
