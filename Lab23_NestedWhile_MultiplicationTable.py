# Lab23_NestedWhile_MultiplicationTable.py
# Title: Nested While Loop - Multiplication Table
# Purpose: Demonstrates printing a multiplication table using nested while loops for numbers 1 to 5.

# Initialize outer loop counter
i = 1

# Outer while loop for first multiplicand
while i <= 5:
    j = 1
    # Inner loop counter initialization
    while j <= 5:
        # Print multiplication result formatted to width 3 and with space
        print(f"{i * j:3}", end=" ")
        j += 1
    # New line after each row is printed
    print()
    i += 1