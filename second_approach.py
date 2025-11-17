from collections import deque

def read_maze(file_path):
    # Read the maze file and store the maze as a 2D list
    maze = []
    with open(file_path, 'r') as file:
        for line in file:
            maze.append(list(line.strip()))
    return maze

def print_maze(maze):
    # Print the current state of the maze
    for row in maze:
        print(''.join(row))

def find_start(maze):
    # Find the starting position in the maze
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == 'S':
                return i, j

def is_valid_move(maze, row, col):
    # Check if a move is valid within the maze boundaries and not hitting a wall ('X')
    if row < 0 or col < 0 or row >= len(maze) or col >= len(maze[row]):
        return False
    if maze[row][col] == 'X':
        return False
    return True

def explore_maze(maze, start_row, start_col):
    # Perform breadth-first search using a queue to explore the maze
    queue = deque([(start_row, start_col, 0)])  # Initialize the queue with the starting position and initial coins collected
    visited = set()  # Track visited positions to avoid revisiting
    max_coins = 0  # Track the maximum coins collected

    while queue:
        row, col, coins = queue.popleft()  # Get the next position from the queue

        if (row, col) in visited:
            continue  # Skip already visited positions

        cell = maze[row][col]
        if cell == 'G':
            max_coins = max(max_coins, coins)  # Update the maximum coins collected if goal ('G') is reached
        elif cell.isdigit():
            coins += int(cell)  # Collect coins if the cell contains a digit

        visited.add((row, col))

        # Generate possible moves: up, down, left, right
        moves = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
        for move in moves:
            new_row, new_col = move
            if is_valid_move(maze, new_row, new_col):
                queue.append((new_row, new_col, coins))  # Add valid moves to the queue

    return max_coins

def solve_maze(file_path):
    # Solve the maze by finding the starting position and exploring the maze
    maze = read_maze(file_path)
    print("Initial maze:")
    print_maze(maze)
    start_row, start_col = find_start(maze)
    coins_collected = explore_maze(maze, start_row, start_col)
    print("Maze solved! Total coins collected:", coins_collected)

# Example usage
solve_maze("maze_11x11.txt")
solve_maze("maze_31x31.txt")
solve_maze("maze_101x101.txt")
