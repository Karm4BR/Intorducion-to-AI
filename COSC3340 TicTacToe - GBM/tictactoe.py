# Author: Gentry Atkinson
# Organization: St. Edward's University
# Date: November 22, 2024

"""
TIC TAC TOE MODULE
You will need to implement the functions in this module.

The O moves are implemented for you, but not very well. Your goal is to
implement the X moves in a way that can consistently beat the O player.

By convention, the board is represented as two sets of tuples, where each tuple
is the position of either an X or an O. The first element of the tuple is the row
and the second element is the column. For example, the following board:

    | X |   | O |
    |---|---|---|
    |   | X |   |
    |---|---|---|
    | O |   |   |
is represented as:
    Xs = {(0, 0), (1, 1)}
    Os = {(0, 2), (2, 0)}
"""

from random import choice, shuffle

# O Moves Second
# This function has been implemented
# Ignore it
def o_computer_move(Xs, Os) -> tuple:
    def get_moves(Xs, Os):
        possible_moves = set([(a, b) for a in range(3) for b in range(3)])
        possible_moves = possible_moves.difference(Xs, Os)
        return list(possible_moves)

    def evaluate(Xs, Os, move) -> int:
        score = 0
        r = move[0]
        c = move[1]

        os_in_row = len(set([(r, 0), (r, 1), (r, 2)]).intersection(Os))
        xs_in_row = len(set([(r, 0), (r, 1), (r, 2)]).intersection(Xs))

        if os_in_row == 2:
            score += 100
        elif xs_in_row == 2:
            score += 99
        elif os_in_row == 1 and xs_in_row == 0:
            score += 10
        elif xs_in_row == 1:
            score += 5

        os_in_col = len(set([(0, c), (1, c), (2, c)]).intersection(Os))
        xs_in_col = len(set([(0, c), (1, c), (2, c)]).intersection(Xs))
        if os_in_col == 2:
            score += 100
        elif xs_in_col == 2:
            score += 99
        elif os_in_col == 1 and xs_in_col == 0:
            score += 10
        elif xs_in_col == 1:
            score += 5

        if r == c:
            os_in_backslash = len(set([(0, 0), (1, 1), (2, 2)]).intersection(Os))
            xs_in_backslash = len(set([(0, 0), (1, 1), (2, 2)]).intersection(Xs))
            if os_in_backslash == 2:
                score += 100
            elif xs_in_backslash == 2:
                score += 99
            elif os_in_backslash == 1 and xs_in_backslash == 0:
                score += 11
            elif xs_in_backslash == 1:
                score += 5

        if c == (2 - r):
            os_in_forwardslash = len(set([(0, 2), (1, 1), (2, 0)]).intersection(Os))
            xs_in_forwardslash = len(set([(0, 2), (1, 1), (2, 0)]).intersection(Xs))
            if os_in_forwardslash == 2:
                score += 100
            elif xs_in_forwardslash == 2:
                score += 99
            elif os_in_forwardslash == 1 and xs_in_forwardslash == 0:
                score += 11
            elif xs_in_forwardslash == 1:
                score += 5

        if move in [(0, 0), (0, 2), (2, 2), (2, 0)]:
            score += 10

        return score

    possible_moves = get_moves(Xs, Os)
    shuffle(possible_moves)
    evals = {move: evaluate(Xs, Os, move) for move in possible_moves}
    evals = {i: j for (i, j) in sorted(evals.items(), key=lambda x: x[1])}
    return list(evals.keys())[-1]

#TODO PARAR FAZER O X mudar de canto aleatoriamente toda vez que o jogo reinicia
# X Moves First - THIS IS THE SMART X
def x_computer_move(Xs, Os) -> tuple:
    # A dictionary to store the best score for each move
    scores = {}
    
    if not Xs and not Os:
        # Define the corner positions
        corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
        # Return a random corner
        return choice(corners)
    
    # Get all possible moves
    possible_moves = get_moves(Xs, Os)
    
    # Iterate through all possible moves to find the best one
    for move in possible_moves:
        new_Xs = Xs.copy()
        new_Xs.add(move)
        scores[move] = minimax(new_Xs, Os, False)
        
    # Find the move with the highest score
    best_score = -float('inf')
    best_moves = []
    
    for move, score in scores.items():
        if score > best_score:
            best_score = score
            best_moves = [move]
        elif score == best_score:
            best_moves.append(move)
            
    # Return one of the best moves randomly
    return best_moves[0]
    
    """
def x_computer_move(Xs, Os) -> tuple:
    """
    #X plays randomly by selecting an available move without any strategy.
    """
    possible_moves = get_moves(Xs, Os)
    if not possible_moves:
        # Should not happen if game loop checks for ties, but for safety:
        return None 
    
    # Selects a random move from the available options
    return choice(possible_moves)
   """     


def minimax(Xs, Os, is_maximising_player):
    # Check for terminal states (win, lose, or draw)
    if x_winner(Xs):
        return 1
    if o_winner(Os):
        return -1
    if len(Xs) + len(Os) == 9:
        return -0.5

    if is_maximising_player: # maximazing player, will check/ try best move
        best_score = -float('inf')
        for move in get_moves(Xs, Os):
            new_Xs = Xs.copy()
            new_Xs.add(move)
            score = minimax(new_Xs, Os, False)
            best_score = max(best_score, score)
        return best_score
    else: # Minimizing player, will check / try worst move
        best_score = float('inf')
        for move in get_moves(Xs, Os):
            new_Os = Os.copy()
            new_Os.add(move)
            score = minimax(Xs, new_Os, True)
            best_score = min(best_score, score)
        return best_score

def get_moves(Xs, Os):
    possible_moves = set([(a, b) for a in range(3) for b in range(3)])
    possible_moves = possible_moves.difference(Xs, Os)
    return list(possible_moves)


# Return True if X wins
def x_winner(Xs: set[tuple]) -> bool:
    winning_combos = [
        # Rows
        {(0, 0), (0, 1), (0, 2)},
        {(1, 0), (1, 1), (1, 2)},
        {(2, 0), (2, 1), (2, 2)},
        # Columns
        {(0, 0), (1, 0), (2, 0)},
        {(0, 1), (1, 1), (2, 1)},
        {(0, 2), (1, 2), (2, 2)},
        # Diagonals
        {(0, 0), (1, 1), (2, 2)},
        {(0, 2), (1, 1), (2, 0)}
    ]
    for combo in winning_combos:
        if combo.issubset(Xs):
            return True
    return False

# Return True if O wins
def o_winner(Os: set[tuple]) -> bool:
    winning_combos = [
        # Rows
        {(0, 0), (0, 1), (0, 2)},
        {(1, 0), (1, 1), (1, 2)},
        {(2, 0), (2, 1), (2, 2)},
        # Columns
        {(0, 0), (1, 0), (2, 0)},
        {(0, 1), (1, 1), (2, 1)},
        {(0, 2), (1, 2), (2, 2)},
        # Diagonals
        {(0, 0), (1, 1), (2, 2)},
        {(0, 2), (1, 1), (2, 0)}
    ]
    for combo in winning_combos:
        if combo.issubset(Os):
            return True
    return False
