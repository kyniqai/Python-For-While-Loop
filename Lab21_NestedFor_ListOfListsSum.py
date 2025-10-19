# Lab21_NestedFor_ListOfListsSum.py
# Title: Nested For Loop - Sum of List of Lists
# Purpose: Demonstrates summing up elements in each sub-list of a list of lists using nested for loops.

# Define a list of lists containing numbers
list_of_lists = [
    [1, 2, 3],
    [4, 5],
    [6, 7, 8, 9]
]

# Iterate over each sub-list in the list of lists
for sublist in list_of_lists:
    # Initialize total for the current sub-list
    total = 0
    # Iterate over each element in the sub-list
    for num in sublist:
        # Add the current number to the total
        total += num
    # Print the sum of the current sub-list
    print("Sum of", sublist, "=", total)