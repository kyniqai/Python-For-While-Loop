# Lab22_NestedWhile_PatternPrinting.py
# Title: Nested While Loop - Pattern Printing
# Purpose: Demonstrates printing a pattern (triangle of stars) using nested while loops.

# Define total rows for the pattern
rows = 5
i = 1

# Outer while loop for each row
while i <= rows:
    # Initialize space counter for leading spaces
    spaces = rows - i
    # Print spaces
    while spaces > 0:
        print(" ", end="")
        spaces -= 1
    # Initialize star counter for printing stars
    stars = 2 * i - 1
    while stars > 0:
        print("*", end="")
        stars -= 1
    # Move to the next line after completing current row
    print()
    # Increment row counter
    i += 1