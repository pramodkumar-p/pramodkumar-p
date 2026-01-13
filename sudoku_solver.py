import time

def read_sudoku(filename):
    """Read Sudoku puzzle from text file"""
    grid = []
    with open(filename, 'r') as file:
        for line in file:
            row = list(map(int, line.strip().split()))
            grid.append(row)
    return grid

def print_sudoku(grid):
    """Print Sudoku grid in a formatted way"""
    for i in range(9):
        for j in range(9):
            print(grid[i][j], end=" ")
        print()
    print()

def find_empty_location(grid):
    """Find an empty cell in the grid (0 represents empty)"""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                return row, col
    return None

def is_valid(grid, row, col, num):
    """Check if num can be placed at grid[row][col]"""

    # Check row
    for x in range(9):
        if grid[row][x] == num:
            return False

    # Check column
    for x in range(9):
        if grid[x][col] == num:
            return False

    # Check 3x3 sub-grid
    start_row = row - row % 3
    start_col = col - col % 3

    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False

    return True

def solve_sudoku(grid):
    """Solve Sudoku using backtracking"""

    empty = find_empty_location(grid)
    if not empty:
        return True  # Puzzle solved

    row, col = empty

    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num

            if solve_sudoku(grid):
                return True

            # Backtrack
            grid[row][col] = 0

    return False

# -------------------- MAIN PROGRAM --------------------

if __name__ == "__main__":
    filename = "sudoku_input.txt"

    sudoku_grid = read_sudoku(filename)

    print("Original Sudoku Puzzle:")
    print_sudoku(sudoku_grid)

    start_time = time.time()

    if solve_sudoku(sudoku_grid):
        end_time = time.time()
        print("Solved Sudoku Puzzle:")
        print_sudoku(sudoku_grid)
        print(f"Execution Time: {end_time - start_time:.6f} seconds")
    else:
        print("No solution exists for the given Sudoku puzzle.")
