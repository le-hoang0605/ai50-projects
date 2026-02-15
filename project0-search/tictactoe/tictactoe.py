"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None

def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    player_turn=0
    for row in board:
        for value in row:
            if(value=="X" or value=="O"):
                player_turn+=1
    if player_turn%2==0:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_actions=set()
    for row_id in range(len(board)):
        for col_id in range (len(board[row_id])):
            if board[row_id][col_id]==EMPTY:
                possible_actions.add((row_id,col_id))
    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action is None or len(action)!=2:
        raise Exception("INVALID")
    row,col=action
    if row<0 or row >=len(board) or col<0 or col>= row >=len(board):
        raise Exception("INVALID")
    if board[row][col]!=EMPTY:
        raise Exception("INVALID")
    modified_board=[row[:] for row in board]
    modified_board[row][col]=player(board)
    return modified_board
    


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for row in board:
        if row.count(row[0])==len(board) and row[0] is not EMPTY:
            return row[0]
    for col in range(len(board)):
        col_value=[board[row][col] for row in range(len(board))]
        if col_value.count(col_value[0])==len(board) and col_value[0] is not EMPTY:
            return col_value[0]
   
    diag=[board[i][i] for i in range(len(board))]
    if diag.count(diag[0])==len(board) and diag[0] is not None:
        return diag[0]
    
    antiDiag=[board[i][len(board)-i-1] for i in range(len(board))]
    if antiDiag.count(antiDiag[0])==len(board) and antiDiag[0] is not None:
        return antiDiag[0]
    return None
        




def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True
    for row in board:
        if EMPTY in row:
            return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board)==X:
        return 1
    elif winner(board)==O:
        return -1
    return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return 
    if player(board)==X:
        bestValue=-math.inf
        bestAction=None
        for action in actions(board):
            currentValue=min_value(result(board,action))
            if currentValue>bestValue:
                bestValue=currentValue
                bestAction=action
        return bestAction
    else:
        bestValue=math.inf
        bestAction=None
        for action in actions(board):
            currentValue=max_value(result(board,action))
            if currentValue<bestValue:
                bestValue=currentValue
                bestAction=action
        return bestAction

        
def max_value(board):
    if terminal(board):
        return utility(board)
    v=-math.inf
    for action in actions(board):
        v=max(v,min_value(result(board,action)))
    return v

def min_value(board):
    if terminal(board):
        return utility(board)
    v=math.inf
    for action in actions(board):
        v=min(v,max_value(result(board,action)))
    return v



