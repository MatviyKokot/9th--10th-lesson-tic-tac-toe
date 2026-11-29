from pprint import pprint


products = [
    "Гречка",
    "Макарони",
    "Спагеті",
    "Картопля",
    "Буряк",
    "Морква",
    "Капуста",
    "Цибуля",
    "Часник",
    "Борошно",
    "Яйця",
    "Соняшникова олія",
    "Вершкове масло",
    "Сіль",
    "Перець",
    "Цукор",
    "Оцет",
    "Сода",
    "Чай",
    "Кава"
]

products_sold = []

commands = [
    "1. Показати список наявних товарів",
    "2. Додати новий товар до списку",
    "3. Додати список товарів",
    "4. Видалити товар за ім'ям",
    "5. Видалити товар за номер",
    "6. Показати відсортований список товарів за ім'ям",
    "7. Продати товар",
    "8. Знайти номер товару за ім'ям",
    "9. Показати список проданих товарів",
    "10. Показати історію продажів",
    "11. Вийти з програми"
]

while True:
    pprint(commands)
    comm = input(f"Виберіть дію (цифру) або введіть 'exit' для завершення:\n-> ")
    if comm.lower() == "exit":
        print("Дякуємо що були з нами")
        break

    if int(comm) <= 0 or int(comm) > len(commands):
        print("Ви ввели не вірну дію, спробуйте ще раз")
        input("Натисніть enter для продовження")
        continue

    if int(comm) == 1:
        pprint(products)
        input("Натисніть enter для продовження")

    elif int(comm) == 2:
        new_prod = input("Введи назву товару\n-> ")
        if new_prod not in products:
            products.append(new_prod)
            input(f"Товар '{new_prod}' успішно додано.\nНатисність enter для продовження ")
        else:
            input(f"Товар '{new_prod}' вже є у списку.\nНатисність enter для продовження ")

    elif int(comm) == 3:
        new_prods = input("Введіть список товарів через пробіл\n-> ")
        new_prod = new_prods.split()
        # products += new_prods
        for prod in new_prods:
            if prod not in products:
                products.append(prod)

    elif int(comm) == 7:
        prod = input("Введіть назву товару\n-> ")
        if prod in products:
            products.remove(prod)
            products_sold.append(prod)
            print(f"Товар '{prod}' продано.")
        else:
            print(f"Товару '{prod}' немає.")

    elif int(comm) == 10:
        pprint(products_sold[::-1])
import colorama
import random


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
    X_R = random.randint(0, 2)
    Y_R = random.randint(0, 2)

    board = []
    for row in BOARD:
        board.append("|".join(row))

    board_str = "\n-----\n".join(board)
    print(board_str)

    if [USER_1] * LEN_BOARD in BOARD or [USER_2] * LEN_BOARD in BOARD:
        print(f"\nГравець № {1 if user == 2 else 2} виграв цей раунд!\n")
        break

    for i in range(LEN_BOARD):
        for j in range(LEN_BOARD):
            BOARD_REVERSE[i][j] = BOARD[j][i]

    if [USER_1] * LEN_BOARD in BOARD_REVERSE or [USER_2] * LEN_BOARD in BOARD_REVERSE:
        print(f"\nГравець № {1 if user == 2 else 2} виграв цей раунд!\n")
        break

    win_line_1 = []
    for i in range(LEN_BOARD):
        win_line_1.append(BOARD[i][i])

    win_line_2 = []
    for i in range(LEN_BOARD):
        win_line_2.append(BOARD[i][LEN_BOARD-i-1])

    if (win_line_1 in [[USER_1] * LEN_BOARD, [USER_2] * LEN_BOARD] or
        win_line_2 in [[USER_1] * LEN_BOARD, [USER_2] * LEN_BOARD]):
        print(f"\nГравець № {1 if user == 2 else 2} виграв цей раунд!\n")
        break

    is_free = False
    for line in BOARD:
        if " " in line:
            is_free = True
            break

    if not is_free:
        print("\nВиграла дружба 😎\n")
        break

    if user == 1:
        coord = input(f"\nГравець № {user} введи координату клитинки через пробіл: ")
        X, Y = coord.split()
    else:
        X, Y = X_R, Y_R

    if BOARD[int(Y)-1][int(X)-1] != " ":
        print(colorama.Fore.RED + "\nДана клітинка вже зайнята, вибери іншу")
        continue

    if user == 1:
        BOARD[int(Y)-1][int(X)-1] = USER_1
        user = 2
    else:
        BOARD[int(Y)-1][int(X)-1] = USER_2
        user = 1

    print("\n----------------------------------------------\n")