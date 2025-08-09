class Cell:
    def __init__(self, has_mine=False):
        self.has_mine = has_mine
        self.revealed = False
        self.flagged = False
        self.adjacent_mines = 0

    def reveal(self):
        self.revealed = True

    def flag(self):
        self.flagged = not self.flagged

    def set_adjacent_mines(self, count):
        self.adjacent_mines = count

    def __str__(self):
        if self.flagged:
            return "F"
        if not self.revealed:
            return "X"
        if self.has_mine:
            return "*"
        return str(self.adjacent_mines) if self.adjacent_mines > 0 else " "