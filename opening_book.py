import chess.polyglot

try:
    BOOK = chess.polyglot.open_reader("books/baron30.bin")
except FileNotFoundError:
    BOOK = None


def get_book_move(board):
    if BOOK is None:

        return None

    try:

        print (BOOK.weighted_choice(board).move)
        return BOOK.weighted_choice(board).move
        
    except IndexError:
        return None