#KG maze generator assignment
import random
import turtle
import time

random.seed()

ROWS = 25
COLS = 25
CELL = 40            # size of each square in pixels
WALL_CHANCE = random.uniform(0.5, 0.3)   # chance an extra cell becomes a wall


def setup_screen():
    """Create the screen and the drawing turtle, and return them."""
    screen = turtle.Screen()
    screen.title("Random Repeatable Maze")
    screen.tracer(0)

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)

    return screen, pen


def carve_path(grid):
    """Mark a path of 0s from the top-left to the bottom-right."""
    r, c = 0, 0
    path = [(r,c)]
    grid[r][c]=0

    while (r,c) !=(ROWS - 1, COLS -1):
        if r == ROWS-1:
            c+=1
        elif c == COLS-1:
            r+=1
        else:
            if random.choice(["down","right"])=="down":
                r+=1
            else:
                c+=1

        grid[r][c]=0
        path.append((r,c))

    return path


def generate_maze():
    """Return a ROWS x COLS grid: 0 = path, 1 = wall."""
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    safe_path = carve_path(grid)

    for r in range(ROWS):
        for c in range(COLS):
            if (r,c) not in safe_path:
                if random.random() < WALL_CHANCE:
                    grid[r][c] = 1

    return grid


def draw_square(pen, x, y, color):
    """Draw one filled square with its top-left corner at (x, y)."""
    pen.penup()
    pen.goto(x,y)
    pen.pendown()
    pen.color("gray", color)
    pen.begin_fill()
    for _ in range(4):
        pen.forward(CELL)
        pen.right(90)
    pen.end_fill()


def draw_maze(pen, grid):
    """Use nested loops to draw every cell in the grid."""
    start_x = -(COLS * CELL) // 2
    start_y = (ROWS * CELL) // 2

    for r in range(ROWS):
        for c in range(COLS):
            x = start_x + (c * CELL)
            y = start_y - (r * CELL)

            if (r, c) == (0, 0):
                draw_square(pen, x, y, "green")   
            elif (r, c) == (ROWS - 1, COLS - 1):
                draw_square(pen, x, y, "red")     
            elif grid[r][c] == 1:
                draw_square(pen, x, y, "black")
            else:
                draw_square(pen, x, y, "white")



def main():
    print("You start at green and end at red.")
    time.sleep(1)
    screen, pen = setup_screen()
    grid = generate_maze()
    draw_maze(pen, grid)
    screen.update()
    screen.mainloop()


main()