# Import pygame and the board logic from board.py
import pygame as pg
from board import MarbleBoard
#sets screen size
WIDTH, HEIGHT = 600, 600
SIZE = (WIDTH, HEIGHT)
#white text
TEXT_COLOUR = (255, 255, 255)
#starts pygame and get up the game window
pg.init()
screen = pg.display.set_mode(SIZE)
#create 2 font sizes for the text and the title
font = pg.font.SysFont('Arial', 24)
big_font = pg.font.SysFont('Arial', 40)


class Game:
    def __init__(self):
        self.board = MarbleBoard() #set up game board
        self.running = True #game is running
        self.game_over = False #game hasnt ended yet
        self.win = False #used to check if player has won
        
        
    def show_instructions(self):
        #wait for the player to click before starting the game
        waiting = True
        
        while waiting:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    exit()
                elif event.type == pg.MOUSEBUTTONDOWN:
                    waiting = False #start game when clicked
        
        
        
        # draw the instruction screen
            screen.fill((30, 30, 30)) #a dark backround
            title = big_font.render("Marble Solitaire", True, TEXT_COLOUR)
            screen.blit(title, (WIDTH//2 - title.get_width()//2, 30))
        # this is the instruction text
            instructions = [
                "Welcome to Marble Solitaire!",
                "How to Play:",
                "- The board starts filled with marbles.",
                "- Click a marble to select it (it will turn red).",
                "- Click an empty hole two spaces away in a line.",
                "- If there's a marble in between,", 
                "your marble will jump over it.",
                "- The jumped marble will be removed.",

                "Goal:",
                "- Try to remove all marbles until only ONE remains.",
                "- Plan your moves carefully—there's no undo!",

                "- Click to select and move marbles.",
                "- Press 'R' to restart the game.",
                "- Press 'Q' to quit anytime.",

                "Click anywhere to begin..."
        
            ]
        
        #show each line of instruction text on the screen
            for i, line in enumerate(instructions):
                text = font.render(line, True, TEXT_COLOUR)
                screen.blit(text, (30, 100 + i * 30))
            
            pg.display.update()

        
    def show_game_over(self):
        # show win/loose message and wait for a r or q press
        waiting = True
        while waiting:
            screen.fill((30, 30, 30)) #clear screen
            #show the message depending if won or lost
            msg = "You Win!" if self.win else "No more moves! Game Over."
            text = big_font.render(msg, True, TEXT_COLOUR)
            screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 50))
            text2 = font.render("Press R to restart or Q to quit.", True, TEXT_COLOUR)
            screen.blit(text2, (WIDTH//2 - text2.get_width()//2, HEIGHT//2 + 10))
            pg.display.update()
            
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False
                    waiting = False
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_q:
                        self.running = False
                        waiting = False

                    elif event.key == pg.K_r:
                        #reset everything to play again
                        self.board.reset_board()
                        self.board.selected = None
                        self.game_over = False
                        self.win = False
                        waiting = False
        
        
    def run(self):
        self.show_instructions() #show how to play first
        
        while self.running:
            self.board.draw(screen) #draw the current board
            pg.display.update()
            
            
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_q:
                        self.running = False

                    elif event.key == pg.K_r:
                        #restart game if r is pressed
                        self.board.reset_board()
                        self.board.selected = None
                        self.game_over = False
                        self.win = False
                elif event.type == pg.MOUSEBUTTONDOWN and not self.game_over:
                    #when mouse is clicked and game is not over
                    x, y = pg.mouse.get_pos()
                    # convert x/y into board row and column
                    row, col = y // (HEIGHT // 7), x // (WIDTH // 7)
                    #skip if the cell is not a valid board space
                    if not self.board.is_valid_pos(row, col):
                        continue
                    #No marble selected yet
                    if self.board.selected is None:
                        if self.board.board[row][col] == 1:
                            self.board.selected = (row, col)
                    
                    else:
                        sr, sc = self.board.selected
                        #clicked the same marble again, deselect it
                        if (row, col) == self.board.selected:
                            self.board.selected = None
                            #clicked a valid empty space, try to jump
                        elif self.board.board[row][col] == 2 and self.board.can_jump(sr, sc, row, col):
                            self.board.perform_jump(sr, sc, row, col)
                            self.board.selected = None
                           #check if game has won
                            if self.board.check_win():
                                self.game_over = True
                                self.win = True
                           # check if no moves are left
                            elif self.board.no_moves_left():
                                self.game_over = True
                       #clicked another marble to change selected marble
                        elif self.board.board[row][col] == 1:
                            self.board.selected = (row, col)
                                
            if self.game_over:
                self.show_game_over() #show the end screen
                
        pg.quit() # exit game when the loop ends
 
#       
if __name__ == "__main__":
    game = Game()
    game.run()