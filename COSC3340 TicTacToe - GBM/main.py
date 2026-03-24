# Author: Gentry Atkinson
# Organization: St. Edward's University
# Date: November 22, 2024


"""
MAIN FILE
Your should not need to modify this file, but you may want to read it to see 
how the game loop works.

You can find the documentation for pygame here:
https://www.pygame.org/docs/
"""

import pygame
import os
from random import shuffle
import tictactoe

# Global Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 800
ITEM_WIDTH = 130
ITEM_HEIGHT = 130
FPS = 20
SCREEN = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# Load Images
BOARD = pygame.transform.scale(
    pygame.image.load(os.path.join('imgs', 'board.png')), (WINDOW_WIDTH, WINDOW_HEIGHT)
)
SELECTOR = pygame.transform.scale(
    pygame.image.load(os.path.join('imgs', 'selector.png')), (ITEM_WIDTH, ITEM_HEIGHT)
)
X_IMG = pygame.transform.scale(
    pygame.image.load(os.path.join('imgs', 'X.png')), (ITEM_WIDTH, ITEM_HEIGHT)
)
O_IMG = pygame.transform.scale(
    pygame.image.load(os.path.join('imgs', 'O.png')), (ITEM_WIDTH, ITEM_HEIGHT)
)


# Function to draw screen
def draw(screen, highlighted, Xs, Os, x_score_label, o_score_label, win_label):
    board_positions = {
        (0, 0): (160, 150),
        (0, 1): (350, 150),
        (0, 2): (530, 150),
        (1, 0): (160, 330),
        (1, 1): (350, 330),
        (1, 2): (530, 330),
        (2, 0): (160, 530),
        (2, 1): (350, 530),
        (2, 2): (530, 530),
    }
    score_positions = {
        'x': (300, 20),
        'o': (640, 20)
    }
    screen.blit(BOARD, (0, 0))
    screen.blit(SELECTOR, board_positions[highlighted])
    for x in Xs:
        screen.blit(X_IMG, board_positions[x])
    for o in Os:
        screen.blit(O_IMG, board_positions[o])
    if x_score_label:
        screen.blit(x_score_label, score_positions['x'])
    if o_score_label:
        screen.blit(o_score_label, score_positions['o'])
    if win_label:
        screen.blit(win_label, (120, 730))


if __name__ == '__main__':

    # Init Game
    pygame.init()
    pygame.display.set_caption('Tic Tac Toe')
    clock = pygame.time.Clock()
    running = True
    pygame.key.set_repeat()

    # Main Font
    main_font = pygame.font.Font(os.path.join('font', 'slkscr.ttf'), 60)

    highlighted = (1, 1)
    Xs = set()
    Os = set()

    X_score = 0
    O_score = 0
    x_turn = True

    win_str = ""
    new_mark = None

    # Draw Initial Screen
    draw(SCREEN, highlighted, Xs, Os, None, None, None)
    pygame.display.update()

    # Main Game Loop
    while running:
        # Get delta time
        clock.tick(FPS)
        dt = clock.get_time()

        # Break main loop if a quit event occurred
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # X moves and then win conditions are checked
        if x_turn:
            new_mark = None
            pygame.time.delay(500)
            new_mark = tictactoe.x_computer_move(Xs, Os)
                
            if new_mark in Os or new_mark in Xs:
                win_str = "Duplicate mark."
                O_score += 1
            else:
                Xs.add(new_mark)
                if tictactoe.x_winner(Xs):
                    win_str = "X wins"
                    X_score += 1
            x_turn = False

        # The game is tied if 9 marks have been made
        elif len(Xs) + len(Os) == 9:
            win_str = "Cat's Game"

        # O moves if X did not finish the game with previous move
        elif win_str == "":
            pygame.time.delay(500)
            new_mark = tictactoe.o_computer_move(Xs, Os)
            
            if new_mark in Os or new_mark in Xs:
                win_str = "Duplicate mark."
                X_score += 1
            else:
                Os.add(new_mark)
                if tictactoe.o_winner(Os):
                    win_str = "O wins"
                    O_score += 1
            x_turn = True

        # Render Scores
        x_score_lbl = main_font.render(str(X_score), 1, (171, 108, 77))
        o_score_lbl = main_font.render(str(O_score), 1, (171, 108, 77))
        win_str_lbl = main_font.render(str(win_str), 1, (171, 108, 77))
        draw(SCREEN, highlighted, Xs, Os, x_score_lbl, o_score_lbl, win_str_lbl)
        
        keys = None

        pygame.display.update()

        # Pause on win
        if win_str != "":
            Xs = set()
            Os = set()
            win_str = ""
            x_turn = True
            pygame.time.delay(2000)
    