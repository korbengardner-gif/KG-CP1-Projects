# KG maze generator assignment
import random
import turtle
import time

random.seed()


def clear_terminal():
    """Clears the extra stuff from the terminal."""
    print("\033[H\033[J", end="")


clear_terminal()

MAX_SIZE = 200  # Prevents giant inputs from freezing the program

while True:
    try:
        x = int(input(f"How wide do you want your maze? (10 to {MAX_SIZE})\n"))
        if x <= 9 or x > MAX_SIZE:
            print(f"Try again, width must be between 10 and {MAX_SIZE}.")
            continue

        y = int(input(f"How long do you want your maze? (10 to {MAX_SIZE})\n"))
        if y <= 9 or y > MAX_SIZE:
            print(f"Try again, length must be between 10 and {MAX_SIZE}.")
            continue

        break
    except ValueError:
        print("Please enter a valid whole number.")

ROWS = y
COLS = x
CELL = max(3, 600 // max(ROWS, COLS))  # Auto-scales square size to fit the screen
WALL_CHANCE = random.uniform(0.55, 0.7)  # Chance an extra cell becomes a wall


def setup_screen():
    """Create the screen and the drawing turtle, and return them."""
    screen = turtle.Screen()
    screen.title("Random Repeatable Maze")
    screen.tracer(0)

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.penup()

    # Configure turtle as a square stamp scaled to CELL pixels
    outline_width = 1 if CELL >= 8 else 0
    pen.shape("square")
    pen.shapesize(stretch_wid=CELL / 20, stretch_len=CELL / 20, outline=outline_width)

    return screen, pen


def carve_path(grid):
    """Carve a repeatable winding path of 0s from top-left to bottom-right."""
    r, c = 0, 0
    path = [(r, c)]
    visited = {(r, c)}
    grid[r][c] = 0

    while (r, c) != (ROWS - 1, COLS - 1):
        neighbors = []

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                neighbors.append((nr, nc))

        if neighbors:
            r, c = random.choice(neighbors)
            visited.add((r, c))
            path.append((r, c))
            grid[r][c] = 0
        else:
            path.pop()
            r, c = path[-1]

    return path


def generate_maze():
    """Return a ROWS x COLS grid: 0 = path, 1 = wall."""
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    random.seed(36)
    safe_path = set(carve_path(grid))  # Instant lookup speed

    random.seed()
    for r in range(ROWS):
        for c in range(COLS):
            if (r, c) not in safe_path:
                if random.random() < WALL_CHANCE:
                    grid[r][c] = 1

    return grid


def draw_maze(pen, grid):
    """Stamp non-white cells and draw the thicker outer border."""
    start_x = -(COLS * CELL) // 2
    start_y = (ROWS * CELL) // 2
    half = CELL / 2

    for r in range(ROWS):
        for c in range(COLS):
            # Skip white path squares since the background is already white
            if grid[r][c] == 0 and (r, c) != (0, 0) and (r, c) != (ROWS - 1, COLS - 1):
                continue

            x = start_x + (c * CELL) + half
            y = start_y - (r * CELL) - half
            pen.goto(x, y)

            if (r, c) == (0, 0):
                pen.color("gray", "green")
            elif (r, c) == (ROWS - 1, COLS - 1):
                pen.color("gray", "red")
            else:
                pen.color("gray", "black")

            pen.stamp()

    # Draw the thicker outer border
    pen.goto(start_x, start_y)
    pen.pendown()
    pen.pencolor("black")
    pen.pensize(3)

    for _ in range(2):
        pen.forward(COLS * CELL)
        pen.right(90)
        pen.forward(ROWS * CELL)
        pen.right(90)


def main():
    print("You start at green and end at red.")
    time.sleep(1)
    screen, pen = setup_screen()
    grid = generate_maze()
    draw_maze(pen, grid)
    screen.update()
    screen.mainloop()


main()
