import turtle
import random

class Game:
    def __init__(self, screen, n_mines):
        self.screen = screen
        self.grid_size = 8
        self.cell_size = 50
        self.n_mines = n_mines
        self.mines = set()
        self.opened = set()
        self.flagged = set()
        self.assign_mines()
        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)
        self.pen.penup()
        # Button properties
        self.mode = "OPEN"
        self.button_x = 0
        self.button_y = self.grid_size * self.cell_size // 2 + 30
        self.button_width = 100
        self.button_height = 40

    def assign_mines(self):
        all_positions = [(row, col) for row in range(self.grid_size) for col in range(self.grid_size)]
        self.mines = set(random.sample(all_positions, self.n_mines))

    def start(self):
        self.draw_grid()
        self.draw_mode_button()
        self.screen.onscreenclick(self.handle_click)

    def draw_grid(self):
        self.pen.clear()
        start_x = -self.grid_size * self.cell_size // 2
        start_y = self.grid_size * self.cell_size // 2

        # Draw grid lines
        self.pen.color("black")
        for i in range(self.grid_size + 1):
            self.pen.goto(start_x, start_y - i * self.cell_size)
            self.pen.pendown()
            self.pen.forward(self.grid_size * self.cell_size)
            self.pen.penup()

        self.pen.left(90)
        for i in range(self.grid_size + 1):
            self.pen.goto(start_x + i * self.cell_size, start_y)
            self.pen.pendown()
            self.pen.forward(-self.grid_size * self.cell_size)
            self.pen.penup()
        self.pen.right(90)

    def draw_mode_button(self):
        pen = turtle.Turtle()
        pen.hideturtle()
        pen.penup()
        pen.goto(self.button_x - self.button_width // 2, self.button_y - self.button_height // 2)
        pen.pendown()
        pen.fillcolor("gray")
        pen.begin_fill()
        for _ in range(2):
            pen.forward(self.button_width)
            pen.left(90)
            pen.forward(self.button_height)
            pen.left(90)
        pen.end_fill()
        pen.penup()
        pen.goto(self.button_x, self.button_y - 10)
        pen.color("white")
        pen.write(self.mode, align="center", font=("Arial", 18, "bold"))
        pen.color("black")
        pen.penup()
        pen.goto(0, 0)

    def toggle_mode(self):
        self.mode = "FLAG" if self.mode == "OPEN" else "OPEN"
        self.draw_mode_button()

    def handle_click(self, x, y):
        # Check if mode button was clicked
        bx1 = self.button_x - self.button_width // 2
        bx2 = self.button_x + self.button_width // 2
        by1 = self.button_y - self.button_height // 2
        by2 = self.button_y + self.button_height // 2
        if bx1 <= x <= bx2 and by1 <= y <= by2:
            self.toggle_mode()
            return

        # Otherwise, handle grid click
        start_x = -self.grid_size * self.cell_size // 2
        start_y = self.grid_size * self.cell_size // 2
        col = int((x - start_x) // self.cell_size)
        row = int((start_y - y) // self.cell_size)

        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            pos = (row, col)
            if self.mode == "FLAG":
                if pos in self.flagged:
                    self.unflag_square(row, col)
                    self.flagged.remove(pos)
                elif pos not in self.opened:
                    self.flag_square(row, col)
                    self.flagged.add(pos)
                return
            # OPEN mode
            if pos in self.opened or pos in self.flagged:
                return
            if pos in self.mines:
                self.reveal_mine(row, col)
                self.screen.onscreenclick(None)
                self.show_message("GAME OVER", "GAME OVER")
            else:
                self.reveal_safe(row, col)
                if self.check_win():
                    self.screen.onscreenclick(None)
                    self.show_message("YOU WON!", "YOU WON!")

    def flag_square(self, row, col):
        self.draw_square(row, col, "yellow")
        x, y = self.get_square_center(row, col)
        self.pen.goto(x, y - 10)
        self.pen.color("red")
        self.pen.write("🚩", align="center", font=("Arial", 18, "bold"))
        self.pen.color("black")

    def unflag_square(self, row, col):
        self.draw_square(row, col, "white")
        count = self.count_adjacent_mines(row, col)
        if (row, col) in self.opened and count > 0:
            self.pen.goto(self.get_square_center(row, col))
            self.pen.color("blue")
            self.pen.write(str(count), align="center", font=("Arial", 18, "bold"))
            self.pen.color("black")

    def reveal_mine(self, row, col):
        self.draw_square(row, col, "red")
        x, y = self.get_square_center(row, col)
        y -= 10  # Adjust for emoji vertical centering
        self.pen.goto(x, y)
        self.pen.color("black")
        self.pen.write("💣", align="center", font=("Arial", 24, "bold"))
        self.pen.color("black")
        
    def reveal_safe(self, row, col):
        turtle.tracer(0,0)
        self.reveal_safe_recursive(row, col)
        turtle.update()
        # Reset the turtle tracer to normal
        turtle.tracer(1,0)

    def reveal_safe_recursive(self, row, col):
        if (row, col) in self.opened:
            return
        self.opened.add((row, col))
        self.draw_square(row, col, "white")
        count = self.count_adjacent_mines(row, col)
        if count > 0:
            self.pen.goto(self.get_square_center(row, col))
            self.pen.color("blue")
            self.pen.write(str(count), align="center", font=("Arial", 18, "bold"))
            self.pen.color("black")
        else:
            # Recursively reveal all adjacent squares
            directions = [
                (-1,  0),  # top
                (-1,  1),  # top-right
                ( 0,  1),  # right
                ( 1,  1),  # bottom-right
                ( 1,  0),  # bottom
                ( 1, -1),  # bottom-left
                ( 0, -1),  # left
                (-1, -1),  # top-left
            ]
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if 0 <= nr < self.grid_size and 0 <= nc < self.grid_size:
                    if (nr, nc) not in self.opened and (nr, nc) not in self.mines:
                        self.reveal_safe(nr, nc)
                        
    def draw_square(self, row, col, color):
        start_x = -self.grid_size * self.cell_size // 2
        start_y = self.grid_size * self.cell_size // 2
        x = start_x + col * self.cell_size
        y = start_y - row * self.cell_size

        self.pen.goto(x, y)
        self.pen.pendown()
        self.pen.fillcolor(color)
        self.pen.begin_fill()
        for _ in range(4):
            self.pen.forward(self.cell_size)
            self.pen.right(90)
        self.pen.end_fill()
        self.pen.penup()
        

    def get_square_center(self, row, col):
        start_x = -self.grid_size * self.cell_size // 2
        start_y = self.grid_size * self.cell_size // 2
        x = start_x + col * self.cell_size + self.cell_size / 2
        y = start_y - row * self.cell_size - self.cell_size / 2
        return (x, y)

    def count_adjacent_mines(self, row, col):
        count = 0
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if 0 <= nr < self.grid_size and 0 <= nc < self.grid_size:
                    if (nr, nc) in self.mines:
                        count += 1
        return count

    def check_win(self):
        return len(self.opened) == self.grid_size * self.grid_size - self.n_mines

    def show_message(self, title, message):
        pen = turtle.Turtle()
        pen.hideturtle()
        pen.penup()
        pen.goto(0, 0)
        pen.color("red" if "GAME OVER" in title else "green")
        pen.write(message, align="center", font=("Arial", 32, "bold"))