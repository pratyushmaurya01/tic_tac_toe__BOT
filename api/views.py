from django.shortcuts import render, redirect
from .bot import best_move , make_move_v , best_move_v
from .game import check_winner, is_draw
from .constants import HUMAN, BOT, EMPTY
import random

def home(request):
    return render(request, "home.html")

def normal_human(request):
    if "board_nh" not in request.session:
        request.session["board_nh"] = [EMPTY] * 9
        request.session["winner_nh"] = None
        request.session["draw_nh"] = False

    board = request.session.get("board_nh")
    winner = request.session.get("winner_nh")
    draw = request.session.get("draw_nh")


    if request.method == "POST":

        if "reset" in request.POST:
            request.session["board_nh"] = [EMPTY] * 9
            request.session["winner_nh"] = None
            request.session["draw_nh"] = False
            return redirect("normal_human")

        if not winner and not draw:
            move = int(request.POST.get("move"))

            if board[move] == EMPTY:
                board[move] = HUMAN
                winner = check_winner(board)

                if not winner:
                    if is_draw(board):
                        draw = True
                    else:
                        bot_move = best_move(board)
                        board[bot_move] = BOT
                        winner = check_winner(board)

                        if not winner and is_draw(board):
                            draw = True

            request.session["board_nh"] = board
            request.session["winner_nh"] = winner
            request.session["draw_nh"] = draw

    return render(request, "normal_human.html", {
        "board": board,
        "winner": winner,
        "draw": draw
    })



def normal_bot(request):
    if "board_nb" not in request.session:
        board = [EMPTY] * 9
        bot_move = random.randint(0,8)
        board[bot_move] = BOT

        request.session["board_nb"] = board
        request.session["winner_nb"] = None
        request.session["draw_nb"] = False

    board = request.session["board_nb"]
    winner = request.session["winner_nb"]
    draw = request.session["draw_nb"]

    if request.method == "POST":

        if "reset" in request.POST:
            request.session["board_nb"] = None
            request.session.pop("board_nb", None)
            request.session.pop("winner_nb", None)
            request.session.pop("draw_nb", None)
            return redirect("normal_bot")

        if not winner and not draw:
            move = int(request.POST.get("move"))

            if board[move] == EMPTY:
                board[move] = HUMAN
                winner = check_winner(board)

                if not winner:
                    if is_draw(board):
                        draw = True
                    else:
                        bot_move = best_move(board)
                        board[bot_move] = BOT
                        winner = check_winner(board)

                        if not winner and is_draw(board):
                            draw = True

            request.session["board_nb"] = board
            request.session["winner_nb"] = winner
            request.session["draw_nb"] = draw

    return render(request, "normal_bot.html", {
        "board": board,
        "winner": winner,
        "draw": draw
    })


def vanishing_human(request):
    if "board_vh" not in request.session:
        request.session["board_vh"] = [EMPTY] * 9
        request.session["moves_vh"] = {HUMAN: [], BOT: []}
        request.session["winner_vh"] = None

    board = request.session["board_vh"]
    moves = request.session["moves_vh"]
    winner = request.session["winner_vh"]

    if request.method == "POST":

        if "reset" in request.POST:
            request.session.pop("board_vh", None)
            request.session.pop("moves_vh", None)
            request.session.pop("winner_vh", None)
            return redirect("vanishing_human")

        if not winner:
            move = int(request.POST.get("move"))

            if board[move] == EMPTY:
                make_move_v(board, moves, HUMAN, move)
                winner = check_winner(board)

                if not winner:
                    bot_move = best_move_v(board, moves)
                    make_move_v(board, moves, BOT, bot_move)
                    winner = check_winner(board)

            

            request.session["board_vh"] = board
            request.session["moves_vh"] = moves
            request.session["winner_vh"] = winner
    oldest_human = None
    oldest_bot = None

    if len(moves[HUMAN]) > 2 :
        oldest_human = moves[HUMAN][0]
    if len(moves[BOT]) > 2:
        oldest_bot = moves[BOT][0]
    return render(request, "vanishing_human.html", {
        "board": board,
        "winner": winner,
        "oldest_human": oldest_human,
        "oldest_bot": oldest_bot
    })

def vanishing_bot(request):
    if "board_vb" not in request.session:
        board = [EMPTY] * 9
        moves = {HUMAN: [], BOT: []}

        bot_move = 0
        make_move_v(board, moves, BOT, bot_move)

        request.session["board_vb"] = board
        request.session["moves_vb"] = moves
        request.session["winner_vb"] = None

    board = request.session["board_vb"]
    moves = request.session["moves_vb"]
    winner = request.session["winner_vb"]

    if request.method == "POST":

        if "reset" in request.POST:
            request.session.pop("board_vb", None)
            request.session.pop("moves_vb", None)
            request.session.pop("winner_vb", None)
            return redirect("vanishing_bot")

        if not winner:
            move = int(request.POST.get("move"))

            if board[move] == EMPTY:
                make_move_v(board, moves, HUMAN, move)
                winner = check_winner(board)

                if not winner:
                    bot_move = best_move_v(board, moves)
                    make_move_v(board, moves, BOT, bot_move)
                    winner = check_winner(board)

            request.session["board_vb"] = board
            request.session["moves_vb"] = moves
            request.session["winner_vb"] = winner

    oldest_human = None
    oldest_bot = None

    if len(moves[HUMAN]) > 2 :
        oldest_human = moves[HUMAN][0]
    if len(moves[BOT]) > 2:
        oldest_bot = moves[BOT][0]
    return render(request, "vanishing_bot.html", {
        "board": board,
        "winner": winner,
        "oldest_human": oldest_human,
        "oldest_bot": oldest_bot
    })