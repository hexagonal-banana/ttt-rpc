"""Command-line interaction loop for the tic-tac-toe client."""

import socket
from xmlrpc.client import Fault, ProtocolError

from ttt_rpc.common.constants import EMPTY_CELL, STATUS_IN_PROGRESS


class TicTacToeCLI:
    """Interactive CLI for playing tic-tac-toe against the server AI."""

    def __init__(self, rpc_client):
        self._client = rpc_client
        self._state = None

    def run(self):
        if not self._check_connection():
            return 1

        print("已连接服务端，开始新对局。")
        if not self._start_new_game():
            return 1

        while True:
            self._print_board()
            if self._state["status"] != STATUS_IN_PROGRESS:
                self._print_result()

            user_input = input("请输入位置(1-9)，n 开新局，q 退出: ").strip().lower()
            if user_input == "q":
                print("已退出游戏。")
                return 0
            if user_input == "n":
                self._start_new_game()
                continue
            if not user_input.isdigit():
                print("输入无效，请输入 1-9、n 或 q。")
                continue

            if self._state["status"] != STATUS_IN_PROGRESS:
                print("当前对局已结束，请输入 n 开新局或 q 退出。")
                continue

            position = int(user_input)
            self._play_turn(position)

    def _check_connection(self):
        try:
            return self._client.ping() == "pong"
        except (OSError, Fault, ProtocolError, socket.error) as exc:
            print("无法连接服务端: {0}".format(exc))
            return False

    def _start_new_game(self):
        try:
            self._state = self._client.new_game()
            print("新对局已创建，玩家先手 (X)。")
            return True
        except (OSError, Fault, ProtocolError, socket.error) as exc:
            print("创建新对局失败: {0}".format(exc))
            return False

    def _play_turn(self, position):
        try:
            result = self._client.make_move(self._state["game_id"], position)
        except Fault as exc:
            print("服务端拒绝请求 ({0}): {1}".format(exc.faultCode, exc.faultString))
            return
        except (OSError, ProtocolError, socket.error) as exc:
            print("与服务端通信失败: {0}".format(exc))
            return

        self._state = result["state"]
        print("你落子到位置 {0}。".format(result["player_move"]))
        if result["ai_move"] is not None:
            print("AI 落子到位置 {0}。".format(result["ai_move"]))

    def _print_board(self):
        board = self._state["board"]
        display = []
        for index, cell in enumerate(board):
            display.append(cell if cell != EMPTY_CELL else str(index + 1))

        print("")
        print(" {0} | {1} | {2} ".format(display[0], display[1], display[2]))
        print("---+---+---")
        print(" {0} | {1} | {2} ".format(display[3], display[4], display[5]))
        print("---+---+---")
        print(" {0} | {1} | {2} ".format(display[6], display[7], display[8]))
        print("")

    def _print_result(self):
        status = self._state["status"]
        if status == "PLAYER_WIN":
            print("你赢了。")
        elif status == "AI_WIN":
            print("AI 获胜。")
        elif status == "DRAW":
            print("本局平局。")
