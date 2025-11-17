def read_maze(file_path):
    maze = []
    with open(file_path, 'r') as file:
        for line in file:
            maze.append(list(line.strip()))
    return maze

def print_maze(maze):
    for row in maze:
        print(''.join(row))

def find_start(maze):
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            if maze[i][j] == 'S':
                return i, j

def is_valid_move(maze, row, col):
    if row < 0 or col < 0 or row >= len(maze) or col >= len(maze[row]):
        return False
    if maze[row][col] == 'X':
        return False
    return True

def solve_maze(file_path):
    # Read the maze from the file
    maze = read_maze(file_path)
    print("Initial maze:")
    print_maze(maze)

    # Find the starting position
    start_row, start_col = find_start(maze)

    # Initialize a stack to keep track of cells to explore
    stack = [(start_row, start_col, 0)]
    max_coins = 0

    while stack:
        # Pop the top cell from the stack
        row, col, coins = stack.pop()

        # Check if the move is valid
        if not is_valid_move(maze, row, col):
            continue

        cell = maze[row][col]
        if cell == 'G':  # Goal reached
            max_coins = max(max_coins, coins)
            continue
        elif cell.isdigit():  # Collect coins
            coins += int(cell)

        maze[row][col] = 'X'  # Mark current cell as visited

        # Add adjacent cells to the stack
        stack.append((row - 1, col, coins))  # Up
        stack.append((row + 1, col, coins))  # Down
        stack.append((row, col - 1, coins))  # Left
        stack.append((row, col + 1, coins))  # Right

    print("Maze solved! Total coins collected:", max_coins)

# Solve the maze for different file paths
solve_maze("maze_11x11.txt")     # Solve a maze with size 11x11
solve_maze("maze_31x31.txt")     # Solve a maze with size 31x31
solve_maze("maze_101x101.txt")   # Solve a maze with size 101x101
