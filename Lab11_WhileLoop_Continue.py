# Lab11_WhileLoop_Continue.py
# Title: While Loop with Continue Statement
# Purpose: Demonstrates the use of continue to skip an iteration in a while loop.

# Initialize counter variable
counter = 0

# Loop until counter is less than 10
while counter < 10:
    # Increment counter first to avoid infinite loop
    counter += 1
    # If the counter is divisible by 3, skip the rest and continue
    if counter % 3 == 0:
        continue
    # Print the counter if not divisible by 3
    print("Counter (not divisible by 3):", counter)