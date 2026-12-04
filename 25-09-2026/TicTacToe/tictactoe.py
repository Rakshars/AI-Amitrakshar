
import math

# Initialize the board and game variables
board = [" " for _ in range(9)]
human = "X"
bot = "O"


def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_win(player):
    # All 8 winning combinations
    win_conditions = [
        # Horizontal rows
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],

        # Vertical columns
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],

        # Diagonals
        [0, 4, 8],
        [2, 4, 6]
    ]

    return any(
        all(board[cell] == player for cell in condition)
        for condition in win_conditions
    )


def check_tie():
    return " " not in board


def minimax(is_maximizing):
    """
    Minimax algorithm:
    Maximizes for Bot (O).
    Minimizes for Human (X).
    """

    if check_win(bot):
        return 1

    if check_win(human):
        return -1

    if check_tie():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = bot
                score = minimax(False)
                board[i] = " "

                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = human
                score = minimax(True)
                board[i] = " "

                best_score = min(score, best_score)

        return best_score


def get_bot_move():
    best_score = -math.inf
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = bot
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    return best_move


def play_game():
    print("--- Welcome to Tic-Tac-Toe: Human (X) vs Bot (O) ---")
    current_player = human  # Human starts first

    while True:
        print_board()

        if current_player == human:

            move = input("Your turn (X). Choose a spot (1-9): ")

            if not move.isdigit() or not (1 <= int(move) <= 9):
                print("Invalid input. Please enter a number between 1 and 9.")
                continue

            index = int(move) - 1

            if board[index] != " ":
                print("That spot is already taken. Try again.")
                continue

            board[index] = human

        else:
            print("Bot (O) is thinking...")

            index = get_bot_move()
            board[index] = bot

            print(f"Bot chose spot {index + 1}")

        # Check for game over
        if check_win(current_player):
            print_board()

            if current_player == human:
                print("Congratulations! You won!")
            else:
                print("The Bot wins! Better luck next time.")

            break

        if check_tie():
            print_board()
            print("It's a tie!")
            break

        # Switch players
        current_player = bot if current_player == human else human


if __name__ == "__main__":
    play_game()
