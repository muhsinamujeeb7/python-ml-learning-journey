
import copy

STARTING_PIECES = {
    'a8': 'bR', 'b8': 'bN', 'c8': 'bB', 'd8': 'bQ',
    'e8': 'bK', 'f8': 'bB', 'g8': 'bN', 'h8': 'bR',

    'a7': 'bP', 'b7': 'bP', 'c7': 'bP', 'd7': 'bP',
    'e7': 'bP', 'f7': 'bP', 'g7': 'bP', 'h7': 'bP',

    'a1': 'wR', 'b1': 'wN', 'c1': 'wB', 'd1': 'wQ',
    'e1': 'wK', 'f1': 'wB', 'g1': 'wN', 'h1': 'wR',

    'a2': 'wP', 'b2': 'wP', 'c2': 'wP', 'd2': 'wP',
    'e2': 'wP', 'f2': 'wP', 'g2': 'wP', 'h2': 'wP'
}

main_board = copy.copy(STARTING_PIECES)


def print_chessboard(board):
    print("\n  a  b  c  d  e  f  g  h")

    for y in '87654321':
        print(y, end=' ')

        for x in 'abcdefgh':
            piece = board.get(x + y, '--')
            print(piece, end=' ')

        print()


print("INTERACTIVE CHESSBOARD")
print("Commands: move, remove, set, reset, clear, fill, quit")

while True:
    print_chessboard(main_board)

    response = input("\n> ").split()

    if not response:
        continue

    command = response[0]

    if command == 'move' and len(response) == 3:
        source = response[1]
        destination = response[2]

        if source in main_board:
            main_board[destination] = main_board[source]
            del main_board[source]
        else:
            print("No piece exists at", source)

    elif command == 'remove' and len(response) == 2:
        main_board.pop(response[1], None)

    elif command == 'set' and len(response) == 3:
        main_board[response[1]] = response[2]

    elif command == 'reset':
        main_board = copy.copy(STARTING_PIECES)

    elif command == 'clear':
        main_board = {}

    elif command == 'fill' and len(response) == 2:
        for y in '87654321':
            for x in 'abcdefgh':
                main_board[x + y] = response[1]

    elif command == 'quit':
        print("Exiting chessboard.")
        break

    else:
        print("Invalid command.")
