# game.py

from .constants import HUMAN, BOT, EMPTY, WIN_COMBINATIONS


def check_winner(board):
    """
    Returns:
        'X' if human wins
        'O' if bot wins
        None if no winner
    """
    for a, b, c in WIN_COMBINATIONS:
        if board[a] == board[b] == board[c] and board[a] != EMPTY:
            return board[a]  
    return None


def is_draw(board):
    """
    Game is draw if:
    - No empty cell
    - No winner
    """
    return EMPTY not in board and check_winner(board) is None
