# Lab29_NestedLoops_AdvancedPattern.py
# Title: Advanced Pattern Printing with Nested Loops
# Purpose: Demonstrates using nested loops to print an advanced pattern (diamond shape pattern).

# Define the maximum width of the diamond pattern (must be odd)
max_width = 7
mid = max_width // 2

# Top part of diamond (including middle row)
for i in range(mid + 1):
    # Print spaces for left indentation
    for j in range(mid - i):
        print(" ", end="")
    # Print stars for current row
    for k in range(2 * i + 1):
        print("*", end="")
    # Newline after row is complete
    print()

# Bottom part of diamond
for i in range(mid - 1, -1, -1):
    # Print spaces for left indentation
    for j in range(mid - i):
        print(" ", end="")
    # Print stars for current row
    for k in range(2 * i + 1):
        print("*", end="")
    # Newline after row is complete
    print()