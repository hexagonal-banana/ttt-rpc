"""Unit tests for the tic-tac-toe AI."""

import unittest

from ttt_rpc.server.ai import choose_move


class AITestCase(unittest.TestCase):
    def test_ai_takes_immediate_winning_move(self):
        board = ["O", "O", "", "X", "", "X", "", "", ""]
        self.assertEqual(3, choose_move(board))

    def test_ai_blocks_player_winning_move(self):
        board = ["X", "X", "", "O", "", "", "", "", ""]
        self.assertEqual(3, choose_move(board))

    def test_ai_prefers_center_then_corner_then_edge(self):
        self.assertEqual(5, choose_move([""] * 9))
        self.assertEqual(1, choose_move(["", "", "", "", "X", "", "", "", ""]))
        self.assertEqual(2, choose_move(["X", "", "O", "", "X", "", "O", "", "X"]))


if __name__ == "__main__":
    unittest.main()
