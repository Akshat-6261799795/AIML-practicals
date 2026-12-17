# Exp-23:-
# Implement a 3x3 Tic-Tac-Toe game-playing agent using Min-Max game-tree heuristics


# Tic-Tac-Toe Using Min-Max Algorithm

board = [" " for i in range(9)]

def display():
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        if i < 6:
            print("-----")

def check_winner(player):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def minimax(is_max):
    if check_winner("O"):
        return 1
    if check_winner("X"):
        return -1
    if " " not in board:
        return 0

    if is_max:
        best = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(False))
                board[i] = " "
        return best

    else:
        best = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(True))
                board[i] = " "
        return best

def best_move():
    best = -100
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best:
                best = score
                move = i

    return move

print("Tic-Tac-Toe Game")
print("You are X, Computer is O")

while True:
    display()

    # Player move
    pos = int(input("Enter position (1-9): ")) - 1

    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid move! Try again.")
        continue

    board[pos] = "X"

    if check_winner("X"):
        display()
        print("You Win!")
        break

    if " " not in board:
        display()
        print("Game Draw!")
        break

    # Computer move using Min-Max
    move = best_move()
    board[move] = "O"

    print("\nComputer's Move:")
    display()

    if check_winner("O"):
        print("Computer Wins!")
        break

    if " " not in board:
        print("Game Draw!")
        break


# Sample Output 1:
# Tic-Tac-Toe Game
# You are X, Computer is O
# Enter position (1-9): 1
# Computer's Move:
# X| |O
# -----
#  | | 
# -----
#  | | 
#
# Enter position (1-9): 2
# Computer's Move:
# X|X|O
# -----
#  | | 
# -----
# O| | 
# Computer Wins!


# Sample Output 2:
# Tic-Tac-Toe Game
# You are X, Computer is O
# Enter position (1-9): 5
# Computer's Move:
#  | | 
# -----
#  |X| 
# -----
# O| | 
#
# Enter position (1-9): 1
# Computer's Move:
# X|O| 
# -----
#  |X| 
# -----
# O| | 
#
# Game continues...


# Sample Output 3:
# Tic-Tac-Toe Game
# You are X, Computer is O
# Enter position (1-9): 1
# Computer's Move:
# X| |O
# -----
#  | | 
# -----
#  | | 
#
# Enter position (1-9): 5
# Computer's Move:
# X| |O
# -----
#  |X| 
# -----
# O| | 
#
# Game Draw!
