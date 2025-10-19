# Lab17_NestedFor_MultiplicationTable.py
# Title: Nested For Loop - Multiplication Table
# Purpose: Demonstrates using nested for loops to print a multiplication table for numbers 1 to 5.

# Outer loop for the first multiplicand
for i in range(1, 6):
    # Initialize a list to hold one row of the multiplication table
    row = []
    # Inner loop for the second multiplicand
    for j in range(1, 6):
        # Append formatted multiplication result for current i and j
        row.append(f"{i*j:3}")
    # Join the row items into a string and print the row of the multiplication table
    print(" ".join(row))