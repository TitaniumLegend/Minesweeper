import turtle
from game import Game

def main():
    # Set up the turtle screen
    screen = turtle.Screen()
    screen.title("Minesweeper")
    screen.bgcolor("lightblue")
    screen.setup(width=600, height=600)
    
    while True:
        try:
            n_mines = int(screen.numinput("Minesweeper", "Enter number of mines (1-64):", minval=1, maxval=64))
            break
        except (ValueError, TypeError):
            continue

    # Initialize the game
    game = Game(screen, n_mines)

    # Start the game loop
    game.start()
    
    turtle.mainloop()

if __name__ == "__main__":
    main()