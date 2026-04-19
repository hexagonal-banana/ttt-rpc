"""XML-RPC service implementation for tic-tac-toe."""

from uuid import uuid4
from xmlrpc.server import Fault, SimpleXMLRPCServer

from ttt_rpc.common.constants import AI_SYMBOL, PLAYER_SYMBOL, STATUS_IN_PROGRESS
from ttt_rpc.common.models import TurnResult
from ttt_rpc.server.ai import choose_move
from ttt_rpc.server.game import (
    GameNotFoundError,
    GameOverError,
    InvalidMoveError,
    apply_move,
    build_state,
    new_session,
)


class TicTacToeService:
    """Expose tic-tac-toe functionality over XML-RPC."""

    def __init__(self):
        self._games = {}

    def ping(self):
        return "pong"

    def new_game(self):
        return self._with_faults(self._new_game)

    def get_game(self, game_id):
        return self._with_faults(self._get_game, game_id)

    def make_move(self, game_id, position):
        return self._with_faults(self._make_move, game_id, position)

    def _new_game(self):
        game_id = uuid4().hex
        session = new_session(game_id)
        self._games[game_id] = session
        return build_state(session).to_dict()

    def _get_game(self, game_id):
        session = self._require_game(game_id)
        return build_state(session).to_dict()

    def _make_move(self, game_id, position):
        session = self._require_game(game_id)
        apply_move(session, position, PLAYER_SYMBOL)
        if session.status != STATUS_IN_PROGRESS:
            return TurnResult(
                player_move=position,
                ai_move=None,
                state=build_state(session),
            ).to_dict()

        ai_move = choose_move(session.board)
        apply_move(session, ai_move, AI_SYMBOL)
        return TurnResult(
            player_move=position,
            ai_move=ai_move,
            state=build_state(session),
        ).to_dict()

    def _require_game(self, game_id):
        if game_id not in self._games:
            raise GameNotFoundError("未找到指定 game_id 的对局。")
        return self._games[game_id]

    def _with_faults(self, func, *args):
        try:
            return func(*args)
        except GameNotFoundError as exc:
            raise Fault(404, str(exc))
        except InvalidMoveError as exc:
            raise Fault(400, str(exc))
        except GameOverError as exc:
            raise Fault(409, str(exc))


def create_server(host, port, service=None):
    """Create and configure an XML-RPC server instance."""

    rpc_service = service or TicTacToeService()
    server = SimpleXMLRPCServer(
        (host, port),
        allow_none=True,
        logRequests=False,
    )
    server.register_introspection_functions()
    server.register_instance(rpc_service, allow_dotted_names=False)
    return server
