"""Shared constants for the tic-tac-toe RPC project."""

from typing import Tuple

PLAYER_SYMBOL = "X"
AI_SYMBOL = "O"
EMPTY_CELL = ""

STATUS_IN_PROGRESS = "IN_PROGRESS"
STATUS_PLAYER_WIN = "PLAYER_WIN"
STATUS_AI_WIN = "AI_WIN"
STATUS_DRAW = "DRAW"

BOARD_SIZE = 9
POSITION_MIN = 1
POSITION_MAX = 9

WINNING_COMBINATIONS: Tuple[Tuple[int, int, int], ...] = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)

CENTER_MOVE = 5
CORNER_MOVES = (1, 3, 7, 9)
EDGE_MOVES = (2, 4, 6, 8)
