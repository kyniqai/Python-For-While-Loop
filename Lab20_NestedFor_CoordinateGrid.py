# Lab20_NestedFor_CoordinateGrid.py
# Title: Nested For Loop - Coordinate Grid
# Purpose: Demonstrates printing a grid of coordinates using nested loops.

# Define grid size
rows = 3
cols = 4

# Outer loop for row index
for i in range(rows):
    # Inner loop for column index
    for j in range(cols):
        # Print coordinate tuple (row, column)
        print(f"({i},{j})", end=" ")
    # Move to the next line after each row of coordinates
    print()