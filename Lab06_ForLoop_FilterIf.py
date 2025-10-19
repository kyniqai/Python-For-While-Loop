# Lab06_ForLoop_FilterIf.py
# Title: For Loop with Conditional Filtering
# Purpose: Demonstrates using a for loop with an if-condition to print only even numbers.

# Define a list of numbers from 1 to 10
numbers = list(range(1, 11))

# Iterate over each number in the list
for number in numbers:
    # Check if the number is even
    if number % 2 == 0:
        # Print the even number
        print("Even number:", number)