import sys
import pygame
import numpy as np 
import random
import copy
from constant import *
pygame.init()
#initialize a pygame module
screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
pygame.display.set_caption("tic tac toe")
screen.fill(BG_COLOR)

class Board:
    def __init__(self):
        self.squares = np.zeros( (3,3) )
        self.empty_sqrs = self.squares
        self.marked_sqrs = 0 
        self.show = False 
    
    def terminal_state(self, show=False):
        for col in range(3):
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                if show:
                    color = CIRCLE_COLOR if self.squares[0][col] == 1 else X_COLOR
                    pygame.draw.line(screen, color, (col * SQ_SIZE + SQ_SIZE // 2, 25), (col * SQ_SIZE + SQ_SIZE // 2, HEIGHT - 25), X_SIZE)
                return self.squares[0][col]
        for row in range(3):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                if show:
                    color = CIRCLE_COLOR if self.squares[row][0] == 1 else X_COLOR
                    pygame.draw.line(screen, color, (25, row * SQ_SIZE + SQ_SIZE // 2), (WIDTH - 25, row * SQ_SIZE + SQ_SIZE // 2), X_SIZE)
                return self.squares[row][0]
        
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            if show:
                color = CIRCLE_COLOR if self.squares[1][1] == 1 else X_COLOR
                start_desc = (20,20)
                end_desc = (WIDTH - 20, HEIGHT - 20)
                pygame.draw.line(screen, color, start_desc, end_desc, X_SIZE)
            return self.squares[0][0]
    
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            if show:
                color = CIRCLE_COLOR if self.squares[1][1] == 1 else X_COLOR
                start_desc = (HEIGHT - 20,20)
                end_desc = (20, WIDTH - 20)
                pygame.draw.line(screen, color, start_desc, end_desc, X_SIZE)
            return self.squares[0][2]

        
    def mark_sqr(self, row, col, player):
        self.squares[row][col] = player
        self.marked_sqrs += 1
        

    def empty_sqr(self, row,col):
        return self.squares[row][col] == 0

    def get_empty(self):
        empty = []
        for r in range(len(self.squares)):
            for c in range(len(self.squares)):
                if self.squares[r][c] == 0:
                    empty.append([r,c])
        
        return empty
    
    #used if Ai make the move first 
    def isEmpty(self):
        return self.marked_sqrs == 0 
    
    def isFull(self):
        return self.marked_sqrs == 9
    

class AI:
    def __init__(self, level=1, player=2):
        self.level = level
        self.player = player
        

    def rnd(self, board):
        empty_sqrs = board.get_empty()
        idx = random.randrange(0, len(empty_sqrs))
        return empty_sqrs[idx]

        
    def minimiax(self, board, maximizing):
        case = board.terminal_state()
        if case == 1:
            return 1 , None
        elif case == 2:
            return -1 , None
        elif board.isFull():
            return 0, None
        
        empty = board.get_empty()
        if maximizing:
            max_eval = -100 
            best_move = None
            for (row, col) in empty:
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, 1)
                eval = self.minimiax(temp_board, False)[0]
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row, col)
            return max_eval, best_move
        
        elif not maximizing:
            min_eval = 100 
            best_move = None 
            for (row, col) in empty:
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, self.player)
                eval = self.minimiax(temp_board, True)[0]
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row, col)
            return min_eval, best_move
        
    def eval(self, main_board):
        if self.level == 0:
            #random move
            move = self.rnd(main_board)
        else:
            #minimax choice 
            eval , move = self.minimiax(main_board, False)
        
        return move 
    
class Game:
    def __init__(self):
        self.board = Board()
        self.player = 1 
        self.gamemode = 'ai'
        self.ai = AI()
        self.running = True 
        self.show_lines()

    def show_lines(self):
        screen.fill( BG_COLOR)
        #vertical
        pygame.draw.line(screen, LINE_COLOR, (SQ_SIZE, 0), (SQ_SIZE, HEIGHT), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (WIDTH - SQ_SIZE, 0), (WIDTH - SQ_SIZE, HEIGHT), LINE_WIDTH)
        #horizontal
        pygame.draw.line(screen, LINE_COLOR, (0, SQ_SIZE), (WIDTH, SQ_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT - SQ_SIZE), (WIDTH, HEIGHT - SQ_SIZE), LINE_WIDTH)
    
    def nxt_player(self):
        self.player = self.player % 2 +1 

    def draw_fig(self, row, col):
        if self.player == 1:
            center = (col * SQ_SIZE + SQ_SIZE // 2 , row * SQ_SIZE + SQ_SIZE // 2)
            pygame.draw.circle(screen, CIRCLE_COLOR, center, RADIUS, CIRCLE_WIDTH)
        else:
            start_desc = (col * SQ_SIZE + OFFSET, row * SQ_SIZE + OFFSET)
            end_desc = (col * SQ_SIZE + SQ_SIZE- OFFSET, row * SQ_SIZE + SQ_SIZE - OFFSET)
            pygame.draw.line(screen, X_COLOR, start_desc, end_desc, X_SIZE)

            start_asc = (col * SQ_SIZE + OFFSET, row * SQ_SIZE + SQ_SIZE - OFFSET)
            end_asc = (col * SQ_SIZE + SQ_SIZE -  OFFSET, row * SQ_SIZE + OFFSET)
            pygame.draw.line(screen, X_COLOR, start_asc, end_asc, X_SIZE)

    def make_move(self, row, col):
        self.board.mark_sqr(row, col, self.player)
        self.draw_fig(row, col)
        self.nxt_player()
    
    def change_mode(self):
        self.gamemode = 'pvp' if self.gamemode == 'ai' else 'ai'
    
    def reset(self):
        self.__init__()

    def isOver(self):
        return self.board.terminal_state(show=True) != None or self.board.isFull()
            
def main():
    game = Game()
    board = game.board
    ai = game.ai
    while True:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g:
                    game.change_mode()
                
                if event.key == pygame.K_r:
                    game.reset()
                    board = game.board
                    ai = game.ai
                
                #change mode of ai
                if event.key == pygame.K_0:
                    ai.level = 0
                
                if event.key == pygame.K_1:
                    ai.level = 1

            if event.type == pygame.MOUSEBUTTONDOWN:

                pos = event.pos
                x = pos[1] // SQ_SIZE
                y = pos[0] // SQ_SIZE
                if board.empty_sqr(x,y) and game.running:
                    game.make_move(x ,y)
     
                    if game.isOver():
                        game.running = False
                            
                   
                    
        if game.gamemode == 'ai' and game.player == ai.player and game.running:
            row, col = ai.eval(board)

            game.make_move(row, col)
           
            
            if game.isOver():
                game.running = False



        pygame.display.update()

main()