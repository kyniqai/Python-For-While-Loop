# Lab12_WhileLoop_MultipleVariables.py
# Title: While Loop with Multiple Variables
# Purpose: Demonstrates a while loop that uses two variables and updates them simultaneously.

# Initialize two variables
a = 1
b = 10

# Loop until a is greater than b
while a < b:
    # Print the current values of a and b
    print("a:", a, "b:", b)
    # Increment a and decrement b to converge towards each other
    a += 1
    b -= 1