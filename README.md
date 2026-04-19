# XML-RPC 井字棋

一个基于 Python 标准库实现的经典井字棋项目，分为客户端和服务端。客户端通过 XML-RPC 与服务端通信，服务端负责棋局校验和 AI 决策。

## 项目结构

```text
ttt_rpc/
  common/   # 共享常量和数据模型
  server/   # 棋局引擎、AI、RPC 服务
  client/   # 命令行交互和 RPC 客户端
tests/      # 单元测试和集成测试
```

## 运行环境

- Python 3.8+
- 无第三方依赖

## 启动方式

启动服务端：

```bash
python3 -m ttt_rpc.server.main --host 127.0.0.1 --port 8000
```

启动客户端：

```bash
python3 -m ttt_rpc.client.main --host 127.0.0.1 --port 8000
```

## RPC 接口

- `ping() -> str`
- `new_game() -> GameState`
- `get_game(game_id: str) -> GameState`
- `make_move(game_id: str, position: int) -> TurnResult`

`GameState` 返回结构：

```python
{
    "game_id": "string",
    "board": ["", "", "", "", "", "", "", "", ""],
    "status": "IN_PROGRESS",
    "winner": None,
    "next_turn": "X",
    "available_moves": [1, 2, 3, 4, 5, 6, 7, 8, 9],
}
```

`TurnResult` 返回结构：

```python
{
    "player_move": 1,
    "ai_move": 5,
    "state": {...GameState...},
}
```

错误码约定：

- `400`: 非法位置或非法落子
- `404`: 未找到对局
- `409`: 对局已结束

## AI 策略

服务端 AI 使用简单启发式策略：

1. 如果本回合可以直接获胜，则优先获胜。
2. 否则如果玩家下一手存在直接获胜点，则优先阻挡。
3. 否则优先选择中心位 `5`。
4. 否则按顺序选择角位 `1, 3, 7, 9`。
5. 否则按顺序选择边位 `2, 4, 6, 8`。

## 运行测试

```bash
python3 -m unittest discover -v
```

测试包括：

- 棋局逻辑单元测试
- AI 策略单元测试
- 基于 localhost 的 XML-RPC 集成冒烟测试

## 手工验收

1. 启动服务端。
2. 启动客户端。
3. 输入 `1-9` 与 AI 对战。
4. 输入 `n` 重开新局，输入 `q` 退出。
5. 验证非法输入会收到中文提示。
6. 关闭服务端后再次操作客户端，验证客户端会输出连接错误而不是崩溃。
