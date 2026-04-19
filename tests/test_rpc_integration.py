"""Integration tests against a real localhost XML-RPC server."""

import threading
import unittest
from xmlrpc.client import Fault, ServerProxy

from ttt_rpc.server.service import TicTacToeService, create_server


class RPCIntegrationTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._service = TicTacToeService()
        cls._server = create_server("127.0.0.1", 0, service=cls._service)
        cls._thread = threading.Thread(target=cls._server.serve_forever, daemon=True)
        cls._thread.start()
        host, port = cls._server.server_address
        cls._proxy = ServerProxy(
            "http://{0}:{1}".format(host, port),
            allow_none=True,
        )

    @classmethod
    def tearDownClass(cls):
        transport = getattr(cls._proxy, "_ServerProxy__transport", None)
        close_method = getattr(transport, "close", None)
        if callable(close_method):
            close_method()
        cls._server.shutdown()
        cls._server.server_close()
        cls._thread.join(timeout=2)

    def test_ping_and_atomic_turn_flow(self):
        self.assertEqual("pong", self._proxy.ping())

        state = self._proxy.new_game()
        self.assertEqual("IN_PROGRESS", state["status"])
        self.assertEqual("X", state["next_turn"])
        self.assertEqual(list(range(1, 10)), state["available_moves"])

        result = self._proxy.make_move(state["game_id"], 1)
        self.assertEqual(1, result["player_move"])
        self.assertEqual(5, result["ai_move"])
        self.assertEqual("X", result["state"]["board"][0])
        self.assertEqual("O", result["state"]["board"][4])
        self.assertEqual("X", result["state"]["next_turn"])

        latest_state = self._proxy.get_game(state["game_id"])
        self.assertEqual(result["state"], latest_state)

    def test_fault_codes_for_invalid_game_invalid_move_and_game_over(self):
        with self.assertRaises(Fault) as missing_game_error:
            self._proxy.get_game("missing")
        self.assertEqual(404, missing_game_error.exception.faultCode)

        state = self._proxy.new_game()
        with self.assertRaises(Fault) as invalid_position_error:
            self._proxy.make_move(state["game_id"], 0)
        self.assertEqual(400, invalid_position_error.exception.faultCode)

        self._proxy.make_move(state["game_id"], 1)
        with self.assertRaises(Fault) as occupied_error:
            self._proxy.make_move(state["game_id"], 1)
        self.assertEqual(400, occupied_error.exception.faultCode)

        terminal_game = self._proxy.new_game()
        self._proxy.make_move(terminal_game["game_id"], 1)
        self._proxy.make_move(terminal_game["game_id"], 2)
        self._proxy.make_move(terminal_game["game_id"], 7)
        final_turn = self._proxy.make_move(terminal_game["game_id"], 8)
        self.assertEqual("AI_WIN", final_turn["state"]["status"])

        with self.assertRaises(Fault) as game_over_error:
            self._proxy.make_move(terminal_game["game_id"], 6)
        self.assertEqual(409, game_over_error.exception.faultCode)


if __name__ == "__main__":
    unittest.main()
