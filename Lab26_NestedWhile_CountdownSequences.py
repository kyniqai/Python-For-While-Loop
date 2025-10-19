# Lab26_NestedWhile_CountdownSequences.py
# Title: Nested While Loop - Countdown Sequences
# Purpose: Demonstrates nested while loops to print multiple countdown sequences side by side.

# Define number of countdown sequences and start value
sequences = 3
start_value = 5
i = 1

# Outer loop for each countdown sequence
while i <= sequences:
    # Initialize inner counter with the start value
    counter = start_value
    print(f"Countdown {i}:", end=" ")
    # Inner loop for countdown from start_value to 1
    while counter > 0:
        # Print the current countdown number
        print(counter, end=" ")
        counter -= 1  # Decrement the countdown number
    # Move to the next line after the current countdown
    print()
    i += 1  # Move to the next sequence