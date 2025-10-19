# Lab16_WhileLoop_ElseClause.py
# Title: While Loop with Else Clause
# Purpose: Demonstrates the use of an else clause with a while loop when the loop completes normally.

# Initialize a counter variable
counter = 0

# Loop until counter reaches 5
while counter < 5:
    # Print the current counter value
    print("Counter:", counter)
    # Increment the counter
    counter += 1
else:
    # This block executes if the while loop condition becomes false (without break)
    print("Loop completed successfully!")