import random

def print_board(board):
    print()
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
    print()

def check_winner(board, player):
    # Rows, columns, and diagonals
    for i in range(3):
        if all([cell == player for cell in board[i]]): return True
        if all([board[j][i] == player for j in range(3)]): return True
    if all([board[i][i] == player for i in range(3)]): return True
    if all([board[i][2 - i] == player for i in range(3)]): return True
    return False

def is_full(board):
    return all([cell in ['X', 'O'] for row in board for cell in row])

def get_available_moves(board):
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] not in ['X', 'O']]

def computer_move(board):
    moves = get_available_moves(board)
    return random.choice(moves)

def main():
    board = [['1', '2', '3'],
             ['4', '5', '6'],
             ['7', '8', '9']]
    
    user = 'X'
    computer = 'O'
    
    print("Welcome to Tic-Tac-Toe!")
    print_board(board)

    while True:
        # Player Move
        move = input("Enter your move (1-9): ")
        if move not in '123456789':
            print("Invalid input.")
            continue
        move = int(move) - 1
        row, col = divmod(move, 3)
        if board[row][col] in ['X', 'O']:
            print("That spot is already taken!")
            continue
        board[row][col] = user
        print_board(board)

        if check_winner(board, user):
            print("🎉 You win!")
            break
        if is_full(board):
            print("It's a draw!")
            break

        # Computer Move
        print("Computer's turn...")
        row, col = computer_move(board)
        board[row][col] = computer
        print_board(board)

        if check_winner(board, computer):
            print("😔 You lost. Computer wins.")
            break
        if is_full(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    main()
