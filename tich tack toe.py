# print(" | | ")
# print("------")
# print(" | | ")
# print("------")
# print(" | | ")
import colorama
import random

X = random.randint(0,2)
Y = random.randint(0,2)

colorama.init(autoreset=True)

LEN_BOARD = 3
BOARD = []
BOARD_REVERSE = []
USER_1 = colorama.Fore.BLUE + "X" + colorama.Fore.RESET
USER_2 = colorama.Fore.RED + "O" + colorama.Fore.RESET

for _ in range(LEN_BOARD):
    row = []
    for _ in range(LEN_BOARD):
        row.append(" ")

    BOARD.append(row)
    BOARD_REVERSE.append(row.copy())
user = 1
while True:
    board = []
    for row in BOARD:
        board.append("|".join(row))

    board_str = "\n------\n".join(board)
    print(board_str)

    if [USER_1] * LEN_BOARD in BOARD or [USER_2] * LEN_BOARD in BOARD:
        print(f"\n Player N {1 if user ==2 else 2} Won this round! \n")
        break

    for i in range(LEN_BOARD):
        for j in range(LEN_BOARD):
            BOARD_REVERSE[i][j] = BOARD[j][i]

    if [USER_1] * LEN_BOARD in BOARD or [USER_2] * LEN_BOARD in BOARD:
        print(f"\n Player N {1 if user ==2 else 2} Won this round! \n")
        break

    cord = input(f"\n Player N {user} put in the codinate square:")
    X, Y = cord.split()

    if BOARD[int(Y)-1][int(X)-1] !=" ":
        print(colorama.Fore.RED + "\n this square is taken, pick another one")
        continue

    if user ==1:
        BOARD[int(Y)-1][int(X)-1]=USER_1
        user = 2
    else:
        BOARD[int(Y)-1][int(X)-1]=USER_2
        user = 1