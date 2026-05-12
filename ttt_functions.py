# ttt_functions.py
# ============================================================
# This is the file you must work in to implement these functions.
#
# The 'board' is a 2D list (a list of lists), representing the game grid:
#     [
#       [" ", "X", "O"],
#       ["O", "X", " "],
#       [" ", " ", "X"]
#     ]
#
# You can access a space using:
#     board[row][col]
# For example, board[0][1] is the top-middle square.
#
# Each cell contains:
#   " "  -> empty space
#   "X"  -> Player X's move
#   "O"  -> Player O's move
#
# Your job is to complete the functions below so the game works correctly.
#
# Testing: to test your functions, you can run the file test_ttt_functions.py,
# which contains a test suite designed to help you test your 4 functions.
# Note that the test suite may not cover every edge case.
# ============================================================

def is_valid_move(board, move):
    """
    Checks if a move is valid.
    move is a tuple (row, col).
    Returns True if the spot is empty and within the board bounds, otherwise False.
    """
    # TODO: implement this
    pass


def place_move(board, move, player):
    """
    Places the player's mark ('X' or 'O') on the board at the given move (row, col).
    Returns the updated board.
    - player is a string, either 'X' or 'O'
    - move is a tuple (row, col)
    - board is 2d list as specified at top of this file
    You can assume any move passed to this function is valid.
    """
    # TODO: implement this
    pass


def check_winner(board):
    """
    Checks if there is a winner.
    Returns 'X' or 'O' if there is a winner, or None if there is not.
    """
    # TODO: implement this
    pass


def is_board_full(board):
    """
    Returns True if there are no empty spaces left, False otherwise.
    """
    # TODO: implement this
    pass
