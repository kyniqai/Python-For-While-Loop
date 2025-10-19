# Lab18_NestedFor_MatrixIteration.py
# Title: Nested For Loop - Matrix Iteration
# Purpose: Demonstrates using nested for loops to iterate over a 2D matrix and print each element.

# Define a 2D matrix (list of lists)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Outer loop to iterate over each row in the matrix
for row in matrix:
    # Inner loop to iterate over each element in the current row
    for element in row:
        # Print the element with a space, without newline
        print(element, end=" ")
    # Print a newline after each row
    print()