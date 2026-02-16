# bot.py

from .constants import HUMAN, BOT, EMPTY , MAX_DEPTH
from .game import check_winner, is_draw
memo_v = {}

def get_state(board, moves, depth, turn):
    return (
        tuple(board),
        tuple(moves[BOT]),
        tuple(moves[HUMAN]),
        depth,
        turn
    )


def make_move_v(board, moves, player, pos):
    removed = None

    board[pos] = player
    moves[player].append(pos)

    if len(moves[player]) > 3:
        removed = moves[player].pop(0)
        board[removed] = EMPTY

    return removed


def undo_move_v(board, moves, player, pos, removed):
    moves[player].pop()
    board[pos] = EMPTY

    if removed is not None:
        moves[player].insert(0, removed)
        board[removed] = player



def minimax_v(board, moves, depth, is_bot_turn, alpha, beta):

    winner = check_winner(board)

    if winner == BOT:
        return 1000 + depth

    if winner == HUMAN:
        return -1000 - depth

    if depth == 0:
        return 0

    state = get_state(board, moves, depth, is_bot_turn)

    if state in memo_v:
        return memo_v[state]

    if is_bot_turn:
        best = -float('inf')

        for i in range(9):
            if board[i] == EMPTY:
                removed = make_move_v(board, moves, BOT, i)
                score = minimax_v(board, moves, depth - 1, False, alpha, beta)
                undo_move_v(board, moves, BOT, i, removed)

                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

    else:
        best = float('inf')

        for i in range(9):
            if board[i] == EMPTY:
                removed = make_move_v(board, moves, HUMAN, i)
                score = minimax_v(board, moves, depth - 1, True, alpha, beta)
                undo_move_v(board, moves, HUMAN, i, removed)

                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break

    memo_v[state] = best
    return best



def best_move_v(board, moves):

    global memo_v
    memo_v = {}

    best_score = -float('inf')
    best_move = None

    for i in range(9):
        if board[i] == EMPTY:
            removed = make_move_v(board, moves, BOT, i)
            score = minimax_v(
                board, moves, MAX_DEPTH-1,
                False,
                -float('inf'),
                float('inf')
            )
            undo_move_v(board, moves, BOT, i, removed)

            if score > best_score:
                best_score = score
                best_move = i

    return best_move


def minimax(board, is_bot_turn):
    winner = check_winner(board)

    if winner == BOT:
        return 1
    if winner == HUMAN:
        return -1
    if is_draw(board):
        return 0

    if is_bot_turn:
        best_score = -float('inf')
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = BOT
                score = minimax(board, False)
                board[i] = EMPTY
                best_score = max(best_score, score)
        return best_score
    else:   
        best_score = float('inf')
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(board, True)
                board[i] = EMPTY
                best_score = min(best_score, score)
        return best_score


def best_move(board):
    best_score = -float('inf')
    move = None

    for i in range(9):
        if board[i] == EMPTY:
            board[i] = BOT
            score = minimax(board, False)
            board[i] = EMPTY

            if score > best_score:
                best_score = score
                move = i

    return move


