"""Thin XML-RPC client wrapper."""

from xmlrpc.client import ServerProxy


class TicTacToeRPCClient:
    """Small convenience wrapper around xmlrpc.client.ServerProxy."""

    def __init__(self, host, port):
        self.endpoint = "http://{0}:{1}".format(host, port)
        self._proxy = ServerProxy(self.endpoint, allow_none=True)

    def ping(self):
        return self._proxy.ping()

    def new_game(self):
        return self._proxy.new_game()

    def get_game(self, game_id):
        return self._proxy.get_game(game_id)

    def make_move(self, game_id, position):
        return self._proxy.make_move(game_id, position)

    def close(self):
        transport = getattr(self._proxy, "_ServerProxy__transport", None)
        close_method = getattr(transport, "close", None)
        if callable(close_method):
            close_method()
