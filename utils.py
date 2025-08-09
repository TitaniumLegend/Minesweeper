def place_mines(board_size, mine_count):
    import random
    mines = set()
    while len(mines) < mine_count:
        mine_position = (random.randint(0, board_size[0] - 1), random.randint(0, board_size[1] - 1))
        mines.add(mine_position)
    return mines

def validate_input(user_input, board_size):
    try:
        x, y = map(int, user_input.split(','))
        if 0 <= x < board_size[0] and 0 <= y < board_size[1]:
            return (x, y)
        else:
            return None
    except ValueError:
        return None

def format_board(board):
    return '\n'.join([' '.join(row) for row in board])