# Lab10_WhileLoop_Break.py
# Title: While Loop with Break Statement
# Purpose: Demonstrates using a break statement in a while loop to exit the loop based on a condition.

# Initialize counter variable
counter = 1

# Loop indefinitely
while True:
    # Check if counter exceeds 5
    if counter > 5:
        # Break out of the loop if condition is met
        break
    # Print the current counter value
    print("Counter:", counter)
    # Increment the counter
    counter += 1