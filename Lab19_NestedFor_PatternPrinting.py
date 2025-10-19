# Lab19_NestedFor_PatternPrinting.py
# Title: Nested For Loop - Pattern Printing
# Purpose: Demonstrates creating a pyramid pattern using nested for loops.

# Number of rows for the pyramid pattern
rows = 5

# Outer loop to handle number of rows
for i in range(1, rows + 1):
    # Print leading spaces for pyramid alignment
    for j in range(rows - i):
        print(" ", end="")
    # Print stars in the pattern based on current row number
    for k in range(2 * i - 1):
        print("*", end="")
    # Move to the next line after printing each row
    print()