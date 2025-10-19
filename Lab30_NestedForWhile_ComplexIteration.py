# Lab30_NestedForWhile_ComplexIteration.py
# Title: Complex Iteration with Nested For and While Loops
# Purpose: Demonstrates a complex nested loop scenario where a for loop iterates over rows (data sets)
# and a nested while loop performs decrementing operations on elements of each row.

# Define a list of lists representing rows of data
data_rows = [
    [10, 20, 30],
    [15, 25],
    [5, 35, 45, 55]
]

# Iterate over each data row using a for loop
for row_index, row in enumerate(data_rows):
    print(f"Row {row_index + 1} processing:")
    # For each row, iterate over each element using a while loop
    i = 0
    while i < len(row):
        # Initialize current value from the data row element
        value = row[i]
        print(f"  Original value: {value}")
        # While loop to decrement the value until it becomes less than 10
        while value >= 10:
            # Print current value during decrementation
            print(f"    Decrement: {value}")
            value -= 10  # Decrement by 10
        # Print final value after decrements
        print(f"    Final value: {value}")
        i += 1  # Move to the next element in the row
    print("Finished processing current row.\n")