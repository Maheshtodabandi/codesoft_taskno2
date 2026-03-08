import math

# Create empty board
board = [" " for _ in range(9)]

# Print board
def print_board():
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--+---+--")
    print()

# Check winner
def check_winner(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],   # Rows
        [0,3,6], [1,4,7], [2,5,8],   # Columns
        [0,4,8], [2,4,6]             # Diagonals
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

# Check draw
def is_draw():
    return " " not in board

# Minimax algorithm
def minimax(is_maximizing):
    if check_winner("X"):
        return 1
    if check_winner("O"):
        return -1
    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

# AI Move
def ai_move():
    best_score = -math.inf
    move = 0
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "X"

# Main Game Loop
print("Tic-Tac-Toe AI (You = O, AI = X)")
print_board()

while True:
    # Human move
    user_move = int(input("Enter position (0-8): "))
    if board[user_move] == " ":
        board[user_move] = "O"
    else:
        print("Invalid move!")
        continue

    print_board()

    if check_winner("O"):
        print("You win!")
        break
    if is_draw():
        print("It's a draw!")
        break

    # AI move
    print("AI is thinking...")
    ai_move()
    print_board()

    if check_winner("X"):
        print("AI wins!")
        break
    if is_draw():
        print("It's a draw!")
        break
