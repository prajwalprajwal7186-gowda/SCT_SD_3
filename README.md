# Sudoku Solver

A Python program that solves Sudoku puzzles using a backtracking algorithm.

## Features
- Solves any valid 9x9 Sudoku puzzle
- Interactive command-line interface
- Input validation
- Clear visualization of the puzzle and solution

## Requirements
- Python 3.x

## How to Use
1. Clone the repository:
   ```
   git clone https://github.com/your-username/sudoku-solver.git
   cd sudoku-solver
   ```

2. Run the program:
   ```
   python sudoku_solver.py
   ```

3. Follow the on-screen instructions to either:
   - Enter your own Sudoku puzzle
   - Use the built-in example puzzle

## Input Format
- Enter numbers 1-9 for given cells
- Use 0 or . (dot) for empty cells
- Example input: `5 3 0 0 7 0 0 0 0` or `53.7.....`

## How It Works
The program uses a backtracking algorithm to solve Sudoku puzzles:
1. Finds the next empty cell
2. Tries numbers 1-9 in that cell
3. Checks if the number is valid in that position
4. Recursively attempts to fill the rest of the board
5. Backtracks if a number doesn't lead to a solution

## Example
```
Original Sudoku:
5 3 . | . 7 . | . . .
6 . . | 1 9 5 | . . .
. 9 8 | . . . | . 6 .
---------------------
8 . . | . 6 . | . . 3
4 . . | 8 . 3 | . . 1
7 . . | . 2 . | . . 6
---------------------
. 6 . | . . . | 2 8 .
. . . | 4 1 9 | . . 5
. . . | . 8 . | . 7 9

Solved Sudoku:
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
---------------------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
---------------------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9
```

## License
This project is open source and available under the [MIT License](LICENSE).
