# play_cli.py
# Temporary file to test the bot logic locally
import random
from bot import best_move , best_move_v , make_move_v
from constants import HUMAN, BOT, EMPTY
from game import check_winner, is_draw



def print_board(board):
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
    print()


def play():
    board = [EMPTY] * 9

    print("You are X | Bot is O")
    print("Positions:")
    print("0 | 1 | 2")
    print("3 | 4 | 5")
    print("6 | 7 | 8")
    while True:
        print_board(board)

        # Human move
        move = int(input("Your move (0-8): "))
        if board[move] != EMPTY:
            print("Invalid move. Try again.")
            continue

        board[move] = HUMAN

        if check_winner(board) or is_draw(board):
            break

        # Bot move
        bot_move = best_move(board)
        board[bot_move] = BOT
        print(f"Bot plays at {bot_move}")

        if check_winner(board) or is_draw(board):
            break

    print_board(board)

    winner = check_winner(board)
    if winner == HUMAN:
        print("You won (this should NOT happen)")
    elif winner == BOT:
        print("Bot wins (as expected)")
    else:
        print("Draw (best you can do)")

def play_bot_first():
    board = [EMPTY] * 9

    print("You are X | Bot is O")
    print("Positions:")
    print("0 | 1 | 2")
    print("3 | 4 | 5")
    print("6 | 7 | 8")
    first_m = random.randint(0,8)
    print(f'bot plays at {first_m}')
    board[first_m] = BOT
    while True:
        print_board(board)

        # Human move
        move = int(input("Your move (0-8): "))
        if board[move] != EMPTY:
            print("Invalid move. Try again.")
            continue

        board[move] = HUMAN

        if check_winner(board) or is_draw(board):
            break

        # Bot move
        bot_move = best_move(board)
        board[bot_move] = BOT
        print(f"Bot plays at {bot_move}")

        if check_winner(board) or is_draw(board):
            break

    print_board(board)

    winner = check_winner(board)
    if winner == HUMAN:
        print("You won (this should NOT happen)")
    elif winner == BOT:
        print("Bot wins (as expected)")
    else:
        print("Draw (best you can do)")


def play_vanishing():
    board = [EMPTY] * 9

    moves = {
        HUMAN: [],
        BOT: []
    }

    print("Vanishing Tic-Tac-Toe")
    print("You are X | Bot is O")
    print("Each player can have only 3 marks.")
    print("Oldest mark disappears on 4th move.")
    print("Positions:")
    print("0 | 1 | 2")
    print("3 | 4 | 5")
    print("6 | 7 | 8")

    while True:
        print_board(board)

        # Human move
        move = int(input("Your move (0-8): "))

        if move < 0 or move > 8 or board[move] != EMPTY:
            print("Invalid move. Try again.")
            continue

        make_move_v(board, moves, HUMAN, move)

        winner = check_winner(board)
        if winner:
            break

        # Bot move
        bot_move = best_move_v(board, moves)
        make_move_v(board, moves, BOT, bot_move)

        print(f"Bot plays at {bot_move}")

        winner = check_winner(board)
        if winner:
            break

    print_board(board)

    if winner == HUMAN:
        print("You won (extremely unlikely)")
    else:
        print("Bot wins (as expected)")


 

if __name__ == "__main__":
    play_vanishing()
