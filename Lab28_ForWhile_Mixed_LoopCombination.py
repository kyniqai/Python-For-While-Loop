# Lab28_ForWhile_Mixed_LoopCombination.py
# Title: Mixed For and While Loops Combination
# Purpose: Demonstrates using a for loop to iterate over items and a while loop inside to perform repeated subtraction.

# Define a list of numbers to process
numbers = [15, 23, 37]

# Iterate over each number in the list using a for loop
for number in numbers:
    # Start with the current number
    temp = number
    print(f"Processing {number}:")
    # While loop to subtract 5 until the temp value is less than or equal to 0
    while temp > 0:
        # Print the current value
        print("  Value:", temp)
        # Subtract 5 from the current value
        temp -= 5
    # Print a separator for clarity between different numbers
    print("  Done processing.\n")