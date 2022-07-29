"""
Tic Tac Toe Player
"""

from copy import deepcopy
import copy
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
    # Initializes the counters of the number of X and O in the board
    counterX, counterO = 0, 0           

    # For each row i in the board:
    for i in range(len(board)):   
        # For each column j in the row:                 
        for j in range(len(board[i])):  
            # if the cell of board is equal to X, add 1 to the counterX                   
            if board[i][j] == X:        
                counterX += 1
            # otherwise if the cell is equal to O, add 1 to the counterO
            elif board[i][j] == O:         
                counterO += 1

    # if the counterX is iqual to the counterO and the board is not the terminal state, return X
    if counterX == counterO and not terminal(board): 
        return X
    # otherwise, return O
    else:                           
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    # set() is an empty set to store the possible actions
    possible_actions = set()                      

    for i in range(len(board)):                                 
        for j in range(len(board[i])):                                  
            # If the cell is empty, add the cell to the set of possible actions
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))                 

    # return the set of possible actions
    return possible_actions                      


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    # If the action is not a valid move, raise an exception.
    if action not in actions(board):        
        raise Exception("Invalid action")

    # If the board is a terminal state, raise an exception.
    elif terminal(board):                   
        raise Exception("Game Over")

    # Get the row i and column j of the input action (move)
    (i, j) = action                                             

    # Create a copy of the input board to make the move (i, j) on the board.
    # deepcopy() is used to copy the board without modifying the original board.
    copy_board = copy.deepcopy(board)        

    # Set the action's cell (i, j) to the player's turn 
    copy_board[i][j] = player(board) 

    # return the new board state
    return copy_board                                                      


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Check if the player has three X in a row horizontally or vertically or diagonally, return X
    if CheckRows(board, X) or CheckCols(board, X) or CheckDiagonal1(board, X) or CheckDiagonal2(board, X): 
        return X
    # if the player has three O in a row horizontally or vertically or diagonally, return O
    elif CheckRows(board, O) or CheckCols(board, O) or CheckDiagonal1(board, O) or CheckDiagonal2(board, O):
        return O
    # if there is no winner, return None
    else: 
        return None


def CheckRows(board, player):
    """
    Checks if the player has three in a row horizontally.
    """
    for i in range(len(board)): 

        # Initialize the counter of the number of X and O in the row to 0         
        counter = 0    

        for j in range(len(board[i])):
            # if the cell is equal to player X or 0, add 1 to the counter            
            if board[i][j] == player:        
                counter += 1    

        # If the counter is equal to the length of the row, return True, otherwise, return False
        if counter == len(board[i]):
            return True 

    return False                


def CheckCols(board, player):
    """
    Checks if the player has three in a row vertically.
    """
    for j in range(len(board[0])):   

        counter = 0  
            
        for i in range(len(board)):     
            if board[i][j] == player:
                counter += 1

        # If the counter is equal to the length of the columns, return True, otherwise, return False
        if counter == len(board):
            return True        

    return False                


def CheckDiagonal1(board, player):
    """
    Checks if the player has three in a row diagonally from the top left to the bottom right.
    """
    counter = 0                         

    for i in range(len(board)):                    
        for j in range(len(board[i])):  
            # if the row is equal to the column and if the cell is equal to the player's turn, add 1 to the counter                    
            if i == j and board[i][j] == player:
                counter += 1

    # if the counter is equal to the length of the row, return True, otherwise, return False
    if counter == len(board[i]):
        return True
    else:
        return False


def CheckDiagonal2(board, player):
    """
    Checks if the player has three in a row diagonally from the bottom left to the top right.
    """
    counter = 0                                      
    
    for i in range(len(board)):                                  
        for j in range(len(board[i])): 
            # (len(board) - i - 1) is used to get the respective column
            if (len(board) - i - 1) == j and board[i][j] == player:
                counter += 1
    
    if counter == len(board[i]):
        return True
    else:
        return False                           
    

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    # if there is a winner or if there is a tie, return True
    if winner(board) or Tie(board):   
        return True
    # otherwise, return False
    else:
        return False
 

def Tie(board):
    """
    Returns True if the game is a tie, False otherwise.
    """
    for i in range(len(board)):
        for j in range(len(board[i])):
            # If there is an empty cell, return False
            if board[i][j] == EMPTY:
                return False

    # if there is no empty cell, return True
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """

    # If X has won the game, the utility is 1. 
    if winner(board) == X:
        return 1

    # If O has won the game, the utility is -1. 
    elif winner(board) == O:
        return -1

    # If the game has ended in a tie, the utility is 0.
    else:
        return 0 


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    
    # If the board is a terminal board, the minimax function should return None.
    if terminal(board):
        return None

    # If the current player is X (maximizer):
    elif player(board) == X:                                           

        # Create an empty set to store the optimal actions (moves) for the current player
        optimal_actions = []   

        # Iterate through the set of possible actions:
        for action in actions(board):    
            
            # Add in the optimal actions set a tuple with the minValue between the next board state and the action         
            # The minimun value is used because the other player will always choose the minimum value        
            optimal_actions.append([minValue(result(board, action)), action])    

        # sorted() is used to sort the optimal actions set
        # key=lambda x: x[0] set the minValue in ascending order
        # reverse=True set the minValue in descending order because the maximizer wants the highest minValue
        # [0][1] only returns the action which is the second element in the optimal actions set
        return sorted(optimal_actions, key=lambda x: x[0], reverse=True)[0][1]     
                                                                                                               
    # If the current player is O (minimizer):
    elif player(board) == O: 

        optimal_actions = []  

        for action in actions(board):  
            # Add in the optimal action set a tuple with the maxValue of the next board state and the action
            # The maximum value is used because the other player will always choose the maximum value                                 
            optimal_actions.append([maxValue(result(board, action)), action])     

        # return the optimal action with the lowest maxValue
        return sorted(optimal_actions, key=lambda x: x[0])[0][1]                  


def minValue(board):
    """
    Returns the minimum value of the board.
    """

    # math.inf is the maximum value of a float number. It is used to represent infinity.
    v = math.inf 
    
    # If the board is a terminal board, the minValue function should return the utility of the board.
    if terminal(board):
        return utility(board)

    # for each action in the actions set::                                             
    for action in actions(board):   

        # maxValue is a function that returns the maximum value of the board                   
        v = min(v, maxValue(result(board, action))) 

    # return the minimum value of the board
    return v                                            


def maxValue(board):
    """
    Returns the maximum value of the board.
    """

    # -math.inf is the minimum value of a float number. It is used to represent infinity.
    v = -math.inf  

    if terminal(board):
        return utility(board)
                                            
    for action in actions(board):   

        # minValue is a function that returns the minimum value of the board                       
        v = max(v, minValue(result(board, action))) 
    
    return v                                            
