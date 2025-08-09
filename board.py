class Board:
    def __init__(self, width, height, num_mines):
        self.width = width
        self.height = height
        self.num_mines = num_mines
        self.board = self.create_board()
        self.place_mines()
        self.calculate_adjacent_mines()

    def create_board(self):
        return [[Cell() for _ in range(self.width)] for _ in range(self.height)]

    def place_mines(self):
        import random
        mines_placed = 0
        while mines_placed < self.num_mines:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            if not self.board[y][x].is_mine:
                self.board[y][x].is_mine = True
                mines_placed += 1

    def calculate_adjacent_mines(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.board[y][x].is_mine:
                    continue
                self.board[y][x].adjacent_mines = self.count_adjacent_mines(x, y)

    def count_adjacent_mines(self, x, y):
        count = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if 0 <= x + i < self.width and 0 <= y + j < self.height:
                    if self.board[y + j][x + i].is_mine:
                        count += 1
        return count

    def reveal_cell(self, x, y):
        cell = self.board[y][x]
        if cell.is_revealed or cell.is_flagged:
            return
        cell.is_revealed = True
        if cell.adjacent_mines == 0:
            self.reveal_adjacent_cells(x, y)

    def reveal_adjacent_cells(self, x, y):
        for i in range(-1, 2):
            for j in range(-1, 2):
                if 0 <= x + i < self.width and 0 <= y + j < self.height:
                    self.reveal_cell(x + i, y + j)

    def flag_cell(self, x, y):
        cell = self.board[y][x]
        if not cell.is_revealed:
            cell.is_flagged = not cell.is_flagged

    def is_game_over(self):
        for row in self.board:
            for cell in row:
                if cell.is_mine and cell.is_revealed:
                    return True
        return False

    def is_winner(self):
        for row in self.board:
            for cell in row:
                if not cell.is_mine and not cell.is_revealed:
                    return False
        return True

class Cell:
    def __init__(self):
        self.is_mine = False
        self.is_revealed = False
        self.is_flagged = False
        self.adjacent_mines = 0