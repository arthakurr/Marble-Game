import pygame as pg #import pygame

ROWS, COLS = 7, 7 
CELL_SIZE = 600 // COLS
#all colours
BG_COLOUR = (30, 30, 30)
BOARD_COLOUR = (200, 180, 150)
MARBLE_COLOUR = (50, 50, 200)
SELECTED_COLOUR = (255, 0, 0)
EMPTY_COLOUR = BG_COLOUR

#load the image
MARBLE_IMAGE = pg.transform.scale(pg.image.load("marble.png"), (CELL_SIZE - 10, CELL_SIZE - 10))

#class to manage the board and game logic
class MarbleBoard:
    def __init__(self):
        #sets board up when game starts
        self.reset_board()
        self.selected = None #nothings selected
        
    def reset_board(self):
        #layout of the board at the start
        #0 is unusable
        #1 is a marble
        #2 is the empty hole in the middle 
        self.board = [
            [0,0,1,1,1,0,0],
            [0,0,1,1,1,0,0],
            [1,1,1,1,1,1,1],
            [1,1,1,2,1,1,1],
            [1,1,1,1,1,1,1],
            [0,0,1,1,1,0,0],
            [0,0,1,1,1,0,0]
    
        ]
        self.selected = None #also resets selected marble
    def draw(self, screen):
        #fills the whole screen with backround colour
        screen.fill(BG_COLOUR)
        #goes through every cell on the board
        for row in range(ROWS):
            for col in range(COLS):
                
                #find the x and y position on the screen
                x = col * CELL_SIZE
                y = row * CELL_SIZE
                #if the value is 0 then it is not a board peice
                if self.board[row][col] == 0:
                    continue
                #draws the board square
                pg.draw.rect(screen, BOARD_COLOUR, (x+2, y+2, CELL_SIZE-4, CELL_SIZE-4))
               # if there is a marble (number 1)
                if self.board[row][col] == 1:
                    #if its selected draw a red circle behind it
                    if self.selected == (row, col):
                        pg.draw.circle(screen, SELECTED_COLOUR, (x + CELL_SIZE // 2, y + CELL_SIZE // 2), CELL_SIZE // 3 + 5)
                    #draw a marble image on the screen
                    screen.blit(MARBLE_IMAGE, (x + 5, y+5))
                    #if the space is empty (number 2) draw a circle to show it
                elif self.board[row][col] == 2:
                    pg.draw.circle(screen, EMPTY_COLOUR, (x + CELL_SIZE//2, y + CELL_SIZE//2), CELL_SIZE//3)
                
    def is_valid_pos(self, row, col):
        # check if the position is inside the board and not a number 0
        return 0 <= row < ROWS and 0 <= col < COLS and self.board[row][col] != 0
        
    def can_jump(self, sr, sc, er, ec):
        #sr, sc = start row/col, er,ec = end row/col
        if not (self.is_valid_pos(er, ec) and self.board[er][ec] == 2):
            return False
        #work out how far we are moving
        dr, dc = er - sr, ec - sc
        
        #vertical jump(2 rows up or down)
        if abs(dr) == 2 and dc == 0:
            jumped_r, jumped_c = sr + dr // 2, sc
        #horrizontal jump(2 columns left/right)
        elif abs(dc) == 2 and dr == 0:
            jumped_r, jumped_c = sr, sc + dc // 2
        #if its not a straight 2 cell move its not allowed
        else:
            return False
        #return true only if the middle space we are jumping over has a marble
        return self.board[jumped_r][jumped_c] == 1
        
    def perform_jump(self, sr, sc, er, ec):
        #find the space we are jumping over
        jumped_r, jumped_c = (sr + er) // 2, (sc + ec) // 2
        #remove the marble from the start and the one in the middle
        self.board[sr][sc] = 2
        self.board[jumped_r][jumped_c] = 2
        #put the marble in the end position
        self.board[er][ec] = 1
        
    def check_win(self):
        #count the marbles, if only one left you win
        return sum(row.count(1) for row in self.board) == 1
        
        
    def no_moves_left(self):
        #looks at the whole board to see if any marble can move
        for r in range(ROWS):
            for c in range(COLS):
                #only check cells that have marbles
                if self.board[r][c] == 1:
                    #check in all 4 directions
                    for dr, dc in [(-2,0), (2,0), (0,-2), (0,2)]:
                        if self.can_jump(r, c, r+dr, c+dc):
                            return False #a move is possible
        #no moves found, return true                    
        return True