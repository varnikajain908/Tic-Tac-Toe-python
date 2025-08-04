print("TIC TAC TOE GAME STARTED!!")
print("BOARD COORDINATES")
print(" 1 | 2 | 3 ")
print("-----------") 
print(" 4 | 5 | 6 ")
print("-----------")
print(" 7 | 8 | 9 ")

def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---------")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def play_game():
    board = [1,2,3,4,5,6,7,8,9]
    win_condition = [(0,1,2),(3,4,5),(6,7,8),(0,4,8),(2,4,6),(0,3,6),(1,4,7),(2,5,8)]
    move_count = 0
    game_over = False

    while not game_over:
        # Player 1
        while True:
            try:
                Player1 = int(input("Player X, choose your number: "))
                if Player1 < 1 or Player1 > 9 or board[Player1 - 1] in ["X", "O"]:
                    print("Invalid move! Try again.")
                else:
                    break
            except ValueError:
                print("Please enter a valid number between 1 and 9.")

        board[Player1 - 1] = "X"
        move_count += 1
        print_board(board)

        for condition in win_condition:
            if board[condition[0]]==board[condition[1]]==board[condition[2]]:
                print("PLAYER X WINS!!!")
                game_over = True
                break

        if game_over:
            break
        if move_count == 9:
            print("ITS A TIE!!!")
            break

        # Player 2
        while True:
            try:
                Player2 = int(input("Player O, choose your number: "))
                if Player2 < 1 or Player2 > 9 or board[Player2 - 1] in ["X", "O"]:
                    print("Invalid move! Try again.")
                else:
                    break
            except ValueError:
                print("Please enter a valid number between 1 and 9.")

        board[Player2 - 1] = "O"
        move_count += 1
        print_board(board)

        for condition in win_condition:
            if board[condition[0]]==board[condition[1]]==board[condition[2]]:
                print("PLAYER O WINS!!!")
                game_over = True
                break

        if move_count == 9 and not game_over:
            print("ITS A TIE!!!")
            game_over = True

play_game()
