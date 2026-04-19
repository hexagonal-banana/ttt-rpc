"""Unit tests for core tic-tac-toe game rules."""

import unittest

from ttt_rpc.common.constants import (
    AI_SYMBOL,
    PLAYER_SYMBOL,
    STATUS_AI_WIN,
    STATUS_DRAW,
    STATUS_PLAYER_WIN,
)
from ttt_rpc.server.game import (
    GameOverError,
    InvalidMoveError,
    apply_move,
    determine_winner,
    evaluate_status,
    new_session,
)


class GameEngineTestCase(unittest.TestCase):
    def test_determine_winner_for_row_column_and_diagonal(self):
        self.assertEqual(PLAYER_SYMBOL, determine_winner(["X", "X", "X", "", "", "", "", "", ""]))
        self.assertEqual(AI_SYMBOL, determine_winner(["O", "", "", "O", "", "", "O", "", ""]))
        self.assertEqual(PLAYER_SYMBOL, determine_winner(["X", "", "", "", "X", "", "", "", "X"]))

    def test_evaluate_status_detects_draw(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        status, winner = evaluate_status(board)
        self.assertEqual(STATUS_DRAW, status)
        self.assertIsNone(winner)

    def test_invalid_position_and_repeated_move_raise(self):
        session = new_session("game-1")
        with self.assertRaises(InvalidMoveError):
            apply_move(session, 0, PLAYER_SYMBOL)

        apply_move(session, 1, PLAYER_SYMBOL)
        session.next_turn = PLAYER_SYMBOL
        with self.assertRaises(InvalidMoveError):
            apply_move(session, 1, PLAYER_SYMBOL)

    def test_finished_game_rejects_new_moves(self):
        session = new_session("game-2")
        session.board = ["X", "X", "X", "", "", "", "", "", ""]
        session.status = STATUS_PLAYER_WIN
        session.winner = PLAYER_SYMBOL
        session.next_turn = ""
        with self.assertRaises(GameOverError):
            apply_move(session, 4, PLAYER_SYMBOL)

    def test_apply_move_updates_winning_status(self):
        session = new_session("game-3")
        session.board = ["O", "O", "", "X", "X", "", "", "", ""]
        session.next_turn = AI_SYMBOL
        apply_move(session, 3, AI_SYMBOL)
        self.assertEqual(STATUS_AI_WIN, session.status)
        self.assertEqual(AI_SYMBOL, session.winner)


if __name__ == "__main__":
    unittest.main()
