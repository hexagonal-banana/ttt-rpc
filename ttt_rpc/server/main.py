"""Command-line entrypoint for the tic-tac-toe XML-RPC server."""

import argparse

from ttt_rpc.server.service import create_server


def parse_args():
    parser = argparse.ArgumentParser(description="启动井字棋 XML-RPC 服务端。")
    parser.add_argument("--host", default="127.0.0.1", help="监听地址")
    parser.add_argument("--port", type=int, default=8000, help="监听端口")
    return parser.parse_args()


def main():
    args = parse_args()
    server = create_server(args.host, args.port)
    actual_host, actual_port = server.server_address
    print("服务端已启动: http://{0}:{1}".format(actual_host, actual_port))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n服务端已停止。")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
