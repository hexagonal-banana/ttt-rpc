"""Core tic-tac-toe game rules and session handling."""

from dataclasses import dataclass, field
from typing import List, Optional

from ttt_rpc.common.constants import (
    AI_SYMBOL,
    BOARD_SIZE,
    EMPTY_CELL,
    PLAYER_SYMBOL,
    POSITION_MAX,
    POSITION_MIN,
    STATUS_AI_WIN,
    STATUS_DRAW,
    STATUS_IN_PROGRESS,
    STATUS_PLAYER_WIN,
    WINNING_COMBINATIONS,
)
from ttt_rpc.common.models import GameState


class GameError(Exception):
    """Base class for domain errors."""


class InvalidMoveError(GameError):
    """Raised when a move is invalid."""


class GameNotFoundError(GameError):
    """Raised when a game session is not found."""


class GameOverError(GameError):
    """Raised when a finished game receives another move."""


@dataclass
class GameSession:
    """Internal mutable server-side game session."""

    game_id: str
    board: List[str] = field(default_factory=lambda: [EMPTY_CELL] * BOARD_SIZE)
    status: str = STATUS_IN_PROGRESS
    winner: Optional[str] = None
    next_turn: str = PLAYER_SYMBOL


def new_session(game_id):
    """Create a new game session with default state."""

    return GameSession(game_id=game_id)


def position_to_index(position):
    """Convert a 1-based board position into a list index."""

    validate_position(position)
    return position - 1


def validate_position(position):
    """Validate that a board position is inside the allowed range."""

    if not isinstance(position, int):
        raise InvalidMoveError("位置必须是整数。")
    if position < POSITION_MIN or position > POSITION_MAX:
        raise InvalidMoveError("位置必须在 1 到 9 之间。")


def available_moves(board):
    """Return remaining moves as 1-based positions."""

    moves = []
    for index, cell in enumerate(board):
        if cell == EMPTY_CELL:
            moves.append(index + 1)
    return moves


def determine_winner(board):
    """Return the winner symbol if any line is complete."""

    for first, second, third in WINNING_COMBINATIONS:
        line = (board[first], board[second], board[third])
        if line[0] and line[0] == line[1] == line[2]:
            return line[0]
    return None


def evaluate_status(board):
    """Evaluate the board and return (status, winner)."""

    winner = determine_winner(board)
    if winner == PLAYER_SYMBOL:
        return STATUS_PLAYER_WIN, winner
    if winner == AI_SYMBOL:
        return STATUS_AI_WIN, winner
    if not available_moves(board):
        return STATUS_DRAW, None
    return STATUS_IN_PROGRESS, None


def apply_move(session, position, symbol):
    """Apply a move for the given symbol and update session state."""

    validate_position(position)
    if session.status != STATUS_IN_PROGRESS:
        raise GameOverError("对局已结束，请重新开始新游戏。")
    if session.next_turn != symbol:
        raise InvalidMoveError("当前回合不允许该棋手落子。")

    index = position_to_index(position)
    if session.board[index] != EMPTY_CELL:
        raise InvalidMoveError("该位置已经被占用。")

    session.board[index] = symbol
    session.status, session.winner = evaluate_status(session.board)
    if session.status == STATUS_IN_PROGRESS:
        session.next_turn = AI_SYMBOL if symbol == PLAYER_SYMBOL else PLAYER_SYMBOL
    else:
        session.next_turn = EMPTY_CELL


def build_state(session):
    """Build a serializable public state from an internal session."""

    return GameState(
        game_id=session.game_id,
        board=list(session.board),
        status=session.status,
        winner=session.winner,
        next_turn=session.next_turn,
        available_moves=available_moves(session.board),
    )
