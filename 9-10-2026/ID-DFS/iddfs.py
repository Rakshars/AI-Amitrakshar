
# Iterative Deepening Depth First Search (IDDFS)

# Graph representation using adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': ['H', 'I'],
    'F': [],
    'G': [],
    'H': [],
    'I': []
}

# Depth Limited Search (DLS)
def DLS(node, goal, depth, path):

    print("  " * (len(path) - 1) + node)

    if node == goal:
        return path + [node]

    if depth <= 0:
        return None

    for child in graph[node]:

        result = DLS(child, goal, depth - 1, path + [node])

        if result is not None:
            return result

    return None


# Iterative Deepening DFS
def IDDFS(start, goal, max_depth):

    for depth in range(max_depth + 1):

        print("\nSearching at depth:", depth)

        result = DLS(start, goal, depth, [])

        if result is not None:
            return result

    return None


# Main program
start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

max_depth = int(input("Enter maximum depth: "))

if start not in graph or goal not in graph:
    print("Invalid start or goal node!")

else:
    result = IDDFS(start, goal, max_depth)

    if result:
        print("\nGoal found!")
        print("Path:", " -> ".join(result))
    else:
        print("\nGoal not found within maximum depth.")
