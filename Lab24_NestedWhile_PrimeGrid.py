# Lab24_NestedWhile_PrimeGrid.py
# Title: Nested While Loop - Prime Number Grid
# Purpose: Demonstrates checking numbers for primality in a grid format using nested while loops.
# Note: For each number in a 3x3 grid starting from 2, checks if the number is prime.

# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    # Start checking from 2
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

# Initialize starting number
num = 2
row = 0

# Outer while loop to represent rows of grid (3 rows)
while row < 3:
    col = 0
    # Inner while loop for columns in grid (3 columns)
    while col < 3:
        # Check if current number is prime
        prime_status = "Prime" if is_prime(num) else "Not Prime"
        # Print the number and its prime status
        print(f"{num}: {prime_status}", end=" | ")
        num += 1  # Move to next number in sequence
        col += 1
    # New line after finishing the row
    print()
    row += 1