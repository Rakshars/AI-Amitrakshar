
import heapq

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

# Possible movements of blank tile (0)
moves = {
    'Up': -3,
    'Down': 3,
    'Left': -1,
    'Right': 1
}


# Display the puzzle
def print_board(state):
    for i in range(0, 9, 3):
        print(state[i], state[i+1], state[i+2])
    print()


# Calculate Manhattan Distance
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            value = state[i]

            # Current position
            current_row = i // 3
            current_col = i % 3

            # Goal position
            goal_index = value - 1
            goal_row = goal_index // 3
            goal_col = goal_index % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


# Generate possible next states
def get_neighbors(state):
    neighbors = []

    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    for move in moves:

        new_row = row
        new_col = col

        if move == 'Up':
            new_row -= 1
        elif move == 'Down':
            new_row += 1
        elif move == 'Left':
            new_col -= 1
        elif move == 'Right':
            new_col += 1

        # Check boundaries
        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_zero = new_row * 3 + new_col

            new_state = list(state)

            # Swap blank tile with adjacent tile
            new_state[zero], new_state[new_zero] = (
                new_state[new_zero], new_state[zero]
            )

            neighbors.append((tuple(new_state), move))

    return neighbors


# Check whether puzzle is solvable
def is_solvable(state):
    tiles = [x for x in state if x != 0]

    inversions = 0

    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1

    return inversions % 2 == 0


# A* Search Algorithm
def astar(start):

    if not is_solvable(start):
        print("This puzzle is not solvable!")
        return

    # Priority queue: (f, g, state, path)
    pq = []

    heapq.heappush(pq, (heuristic(start), 0, start, []))

    visited = set()

    while pq:

        f, g, current, path = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        # Goal test
        if current == goal:
            print("Goal state reached!")
            print("Total moves:", g)
            print("Path:", path)

            print("\nSolution steps:")

            print_board(start)

            for state, move in path:
                print("Move:", move)
                print_board(state)

            return

        # Expand current state
        for neighbor, move in get_neighbors(current):

            if neighbor not in visited:

                new_g = g + 1
                new_h = heuristic(neighbor)
                new_f = new_g + new_h

                new_path = path + [(neighbor, move)]

                heapq.heappush(
                    pq,
                    (new_f, new_g, neighbor, new_path)
                )

    print("No solution found!")


# Main program
print("Enter the initial state (use 0 for blank space):")

start = []

for i in range(9):
    start.append(int(input(f"Enter tile {i+1}: ")))

start = tuple(start)

if sorted(start) != list(range(9)):
    print("Invalid puzzle! Enter numbers 0 to 8 exactly once.")
else:
    print("\nInitial State:")
    print_board(start)

    print("Solving using A* Search...\n")
    astar(start)
