# Lab07_ForLoop_Sorted.py
# Title: For Loop Iterating over Sorted List
# Purpose: Demonstrates sorting a list and then iterating through the sorted elements.

# Define a list of random numbers
numbers = [42, 7, 19, 73, 3]

# Sort the list of numbers in ascending order
sorted_numbers = sorted(numbers)

# Iterate over each number in the sorted list
for num in sorted_numbers:
    # Print the sorted number
    print("Sorted number:", num)