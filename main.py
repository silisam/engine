import chess

from engine import find_best_move

board = chess.Board()

while True:
    try:
        command = input().strip()
    except EOFError:
        break

    if command == "uci":
        print("SamunShakkiBotti")
        print("id author mutsis pillu")
        print("uciok", flush=True)

    elif command == "isready":
        print("readyok", flush=True)

    elif command == "ucinewgame":
        board.reset()

    elif command.startswith("position"):
        parts = command.split()

        if parts[1] == "startpos":
            board = chess.Board()

            if "moves" in parts:
                index = parts.index("moves")
                for move in parts[index + 1:]:
                    board.push_uci(move)

        elif parts[1] == "fen":

            if "moves" in parts:
                index = parts.index("moves")
                fen = " ".join(parts[2:index])
                board = chess.Board(fen)

                for move in parts[index + 1:]:
                    board.push_uci(move)
            else:
                fen = " ".join(parts[2:])
                board = chess.Board(fen)

    elif command.startswith("go"):
        move = find_best_move(board, depth=4)

        if move is None:
            print("bestmove 0000", flush=True)
        else:
            print(f"bestmove {move.uci()}", flush=True)

    elif command == "quit":
        break