board: list[list[str]] = [["_" for _ in range(3)] for _ in range(3)]


def is_draw(board: list[list[str]]):
    for row in board:
        for cell in row:
            if cell == "_":
                return False
    return True


def check_winner(board: list[list[str]]) -> str | None:

    if (board[0][0] == board[1][1] == board[2][2] == "X") or (
        board[0][2] == board[1][1] == board[2][0] == "X"
    ):
        return "X is the winner!"

    if (board[0][0] == board[1][1] == board[2][2] == "O") or (
        board[0][2] == board[1][1] == board[2][0] == "O"
    ):
        return "O is the winner!"

    for i in range(len(board)):
        if (board[i][0] == board[i][1] == board[i][2] == "X") or (
            board[0][i] == board[1][i] == board[2][i] == "X"
        ):
            return "X is the winner!"

        if (board[i][0] == board[i][1] == board[i][2] == "O") or (
            board[0][i] == board[1][i] == board[2][i] == "O"
        ):
            return "O is the winner!"


def display_board(board: list[list[str]]):
    for row in board:
        print(row, "\n")


def make_a_move(board: list[list[str]], symbol: str):
    if symbol != "X" and symbol != "O":
        raise ValueError('The symbol must be either "X" or "O"')

    while True:
        try:

            while True:
                row: int = int(input("Select a row: "))

                if row not in range(1, 4):
                    print("Selected row is out of range")
                    continue
                else:
                    break

            while True:
                column = int(input("Select a column: "))

                if column not in range(1, 4):
                    print("Selected column is out of range")
                    continue
                else:
                    break

            cell = board[row - 1][column - 1]

            if cell != "_":
                print("The cell is already taken")
            else:
                board[row - 1][column - 1] = symbol
                break

        except ValueError as error:
            print(error)


# The game
move = 0
current_symbol = None

while True:
    if move % 2 == 0:
        current_symbol = "X"
    else:
        current_symbol = "O"

    print("\n", f"TIK TAK TOE! '{current_symbol}' make their move")
    display_board(board)

    make_a_move(board, current_symbol)
    move += 1
    result = check_winner(board)

    if is_draw(board):
        display_board(board)
        print("Draw...")
        break

    if result != None:
        display_board(board)
        print(result)
        break
