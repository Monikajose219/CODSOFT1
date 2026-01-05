"""
Project: Tic-Tac-Toe AI using Minimax Algorithm
Author: Monika Jose
Description: An unbeatable Tic-Tac-Toe AI that plays optimally
against a human player using game theory.
"""

import math

HUMAN = "X"
AI = "O"
EMPTY = " "

def create_board():
    return [[EMPTY for _ in range(3)] for _ in range(3)]

def display_board(board):
    print("\nCurrent Board:")
    for i, row in enumerate(board):
        print(" | ".join(row))
        if i < 2:
            print("--+---+--")
    print()

def available_moves(board):
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY]

def check_winner(board):
    lines = []

    # Rows and columns
    for i in range(3):
        lines.append(board[i])
        lines.append([board[0][i], board[1][i], board[2][i]])

    # Diagonals
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    if [AI]*3 in lines:
        return AI
    if [HUMAN]*3 in lines:
        return HUMAN
    if not available_moves(board):
        return "Draw"
    return None

def minimax(board, is_maximizing):
    result = check_winner(board)
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i, j in available_moves(board):
            board[i][j] = AI
            score = minimax(board, False)
            board[i][j] = EMPTY
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i, j in available_moves(board):
            board[i][j] = HUMAN
            score = minimax(board, True)
            board[i][j] = EMPTY
            best_score = min(score, best_score)
        return best_score

def ai_move(board):
    best_score = -math.inf
    best_move = None

    for i, j in available_moves(board):
        board[i][j] = AI
        score = minimax(board, False)
        board[i][j] = EMPTY

        if score > best_score:
            best_score = score
            best_move = (i, j)

    board[best_move[0]][best_move[1]] = AI

def human_move(board):
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            row, col = divmod(move, 3)
            if board[row][col] == EMPTY:
                board[row][col] = HUMAN
                break
            else:
                print("That position is already taken. Please choose another.")
        except:
            print("Invalid input. Enter a number between 1 and 9.")

def play_game():
    board = create_board()
    print("\n🎮 Welcome to Tic-Tac-Toe!")
    print("You are X | AI is O")
    print("Enter positions using numbers 1–9 (left to right)\n")

    display_board(board)

    while True:
        human_move(board)
        display_board(board)

        if check_winner(board):
            break

        print("🤖 AI is thinking...\n")
        ai_move(board)
        display_board(board)

        if check_winner(board):
            break

    winner = check_winner(board)
    if winner == HUMAN:
        print("🎉 Congratulations! You won!")
    elif winner == AI:
        print("🤖 AI wins! Better luck next time.")
    else:
        print("🤝 It's a draw! Well played.")

# Start the game
play_game()
