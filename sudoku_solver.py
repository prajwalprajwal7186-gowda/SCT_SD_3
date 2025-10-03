def print_board(board):
    """Print the Sudoku board in a readable format."""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j] if board[i][j] != 0 else '.', end=" ")
        print()

def find_empty(board):
    """Find an empty cell in the board (represented by 0)."""
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)  # row, column
    return None

def is_valid(board, num, pos):
    """Check if placing 'num' at position 'pos' is valid."""
    # Check row
    if num in board[pos[0]]:
        return False
    
    # Check column
    if num in [board[i][pos[1]] for i in range(9)]:
        return False
    
    # Check 3x3 box
    box_x = pos[1] // 3
    box_y = pos[0] // 3
    
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False
    return True

def solve_sudoku(board):
    """Solve the Sudoku puzzle using backtracking."""
    find = find_empty(board)
    if not find:
        return True  # Puzzle solved
    
    row, col = find
    
    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            
            if solve_sudoku(board):
                return True
                
            board[row][col] = 0  # Backtrack
            
    return False

def get_user_input():
    """Get Sudoku puzzle input from the user."""
    print("Enter your Sudoku puzzle row by row.")
    print("Use numbers 1-9 for given numbers and 0 or . for empty cells.")
    print("Example row: 5 3 0 0 7 0 0 0 0\n")
    
    board = []
    for i in range(9):
        while True:
            row_input = input(f"Enter row {i+1}: ").strip()
            # Remove any non-digit characters and replace . with 0
            row_digits = [c for c in row_input if c.isdigit() or c == '.']
            row = [0 if c in '0.' else int(c) for c in row_digits[:9]]
            
            if len(row) < 9:
                print("Please enter at least 9 numbers (use 0 or . for empty cells)")
                continue
                
            # Pad with zeros if less than 9 numbers provided
            row += [0] * (9 - len(row))
            board.append(row[:9])  # Take only first 9 numbers if more provided
            break
    return board

def main():
    print("Sudoku Solver")
    print("=============")
    
    while True:
        print("\nChoose an option:")
        print("1. Enter a new Sudoku puzzle")
        print("2. Use example puzzle")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '3':
            print("Goodbye!")
            return
            
        if choice == '2':
            # Example puzzle
            board = [
                [5, 3, 0, 0, 7, 0, 0, 0, 0],
                [6, 0, 0, 1, 9, 5, 0, 0, 0],
                [0, 9, 8, 0, 0, 0, 0, 6, 0],
                [8, 0, 0, 0, 6, 0, 0, 0, 3],
                [4, 0, 0, 8, 0, 3, 0, 0, 1],
                [7, 0, 0, 0, 2, 0, 0, 0, 6],
                [0, 6, 0, 0, 0, 0, 2, 8, 0],
                [0, 0, 0, 4, 1, 9, 0, 0, 5],
                [0, 0, 0, 0, 8, 0, 0, 7, 9]
            ]
            break
            
        elif choice == '1':
            board = get_user_input()
            break
            
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
    
    print("Original Sudoku puzzle:")
    print_board(board)
    print("\nSolving...\n")
    
    if solve_sudoku(board):
        print("Solved Sudoku:")
        print_board(board)
    else:
        print("No solution exists for this Sudoku puzzle.")

if __name__ == "__main__":
    main()
