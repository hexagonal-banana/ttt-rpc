"""Command-line entrypoint for the tic-tac-toe client."""

import argparse

from ttt_rpc.client.cli import TicTacToeCLI
from ttt_rpc.client.rpc_client import TicTacToeRPCClient


def parse_args():
    parser = argparse.ArgumentParser(description="启动井字棋命令行客户端。")
    parser.add_argument("--host", default="127.0.0.1", help="服务端地址")
    parser.add_argument("--port", type=int, default=8000, help="服务端端口")
    return parser.parse_args()


def main():
    args = parse_args()
    client = TicTacToeRPCClient(args.host, args.port)
    try:
        return TicTacToeCLI(client).run()
    finally:
        client.close()


if __name__ == "__main__":
    raise SystemExit(main())
