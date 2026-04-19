"""Shared data models used by both client and server."""

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class GameState:
    """Serializable public game state."""

    game_id: str
    board: List[str]
    status: str
    winner: Optional[str]
    next_turn: str
    available_moves: List[int]

    def to_dict(self) -> Dict[str, object]:
        return {
            "game_id": self.game_id,
            "board": list(self.board),
            "status": self.status,
            "winner": self.winner,
            "next_turn": self.next_turn,
            "available_moves": list(self.available_moves),
        }


@dataclass
class TurnResult:
    """Serializable turn result returned by the RPC layer."""

    player_move: int
    ai_move: Optional[int]
    state: GameState

    def to_dict(self) -> Dict[str, object]:
        return {
            "player_move": self.player_move,
            "ai_move": self.ai_move,
            "state": self.state.to_dict(),
        }
