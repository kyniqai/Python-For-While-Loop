# Lab14_WhileLoop_Factorial.py
# Title: While Loop to Calculate Factorial
# Purpose: Demonstrates the use of a while loop to calculate the factorial of a given number.

# Define the number for which factorial is to be calculated
number = 6
# Store the initial factorial result
factorial = 1
# Initialize counter
counter = 1

# Loop until counter exceeds the number
while counter <= number:
    # Multiply current factorial by counter
    factorial *= counter
    # Increment counter
    counter += 1

# Print the factorial result
print("Factorial of", number, "is", factorial)