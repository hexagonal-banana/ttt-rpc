"""Simple defensive AI strategy for tic-tac-toe."""

from ttt_rpc.common.constants import (
    AI_SYMBOL,
    CENTER_MOVE,
    CORNER_MOVES,
    EDGE_MOVES,
    PLAYER_SYMBOL,
)
from ttt_rpc.server.game import available_moves, determine_winner, position_to_index


def choose_move(board):
    """Choose the AI move using a small deterministic heuristic."""

    winning_move = find_winning_move(board, AI_SYMBOL)
    if winning_move is not None:
        return winning_move

    blocking_move = find_winning_move(board, PLAYER_SYMBOL)
    if blocking_move is not None:
        return blocking_move

    for move in (CENTER_MOVE,) + CORNER_MOVES + EDGE_MOVES:
        if move in available_moves(board):
            return move

    raise ValueError("没有可用落子位置。")


def find_winning_move(board, symbol):
    """Return an immediate winning move for a symbol, if one exists."""

    for move in available_moves(board):
        projected_board = list(board)
        projected_board[position_to_index(move)] = symbol
        if determine_winner(projected_board) == symbol:
            return move
    return None
