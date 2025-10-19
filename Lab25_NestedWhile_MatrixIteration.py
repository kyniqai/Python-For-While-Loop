# Lab25_NestedWhile_MatrixIteration.py
# Title: Nested While Loop - Matrix Iteration
# Purpose: Demonstrates iterating over a 2D matrix using nested while loops and printing each element.

# Define a 2D matrix as a list of lists
matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

# Outer loop index for rows
i = 0
while i < len(matrix):
    # Initialize inner loop index for columns
    j = 0
    while j < len(matrix[i]):
        # Print the current matrix element with a trailing space
        print(matrix[i][j], end=" ")
        j += 1  # Move to the next column
    # New line after each row is printed
    print()
    i += 1  # Move to the next row