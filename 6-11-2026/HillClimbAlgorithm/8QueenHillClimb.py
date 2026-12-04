import random

N = 8

# Calculate the number of pairs of queens attacking each other
def heuristic(board):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            # Same row or diagonal
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Generate a random initial board
def random_board():
    return [random.randint(0, N - 1) for _ in range(N)]


# Display the chessboard
def print_board(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")
        print()


# Hill Climbing algorithm
def hill_climbing():

    board = random_board()

    while True:

        current_h = heuristic(board)

        # Solution found
        if current_h == 0:
            return board

        best_board = board[:]
        best_h = current_h

        # Try moving each queen to every other row
        for col in range(N):
            for row in range(N):

                new_board = board[:]
                new_board[col] = row

                new_h = heuristic(new_board)

                if new_h < best_h:
                    best_h = new_h
                    best_board = new_board

        # Local minimum reached
        if best_h >= current_h:
            return None

        # Move to the best neighboring state
        board = best_board


# Random restart hill climbing
def solve_8_queens():

    attempts = 0

    while True:
        attempts += 1

        solution = hill_climbing()

        if solution is not None:
            print("Solution Found!")
            print("Attempts:", attempts)
            print("Heuristic Value:", heuristic(solution))
            print("\nChessboard:")
            print_board(solution)
            return

# Main program
if __name__ == "__main__":
    solve_8_queens()