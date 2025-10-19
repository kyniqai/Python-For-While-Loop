# Lab15_WhileLoop_PrimeCheck.py
# Title: While Loop Based Prime Number Check
# Purpose: Demonstrates checking if a number is a prime using a while loop.

# Define the number to check for primality
n = 29
# Flag to indicate if n is prime; default is True
is_prime = True
# Initialize divisor starting from 2
divisor = 2

# Loop while divisor is less than n
while divisor < n:
    # Check if n is divisible by the current divisor
    if n % divisor == 0:
        # If divisible, n is not prime; set flag to False and break out
        is_prime = False
        break
    # Increment divisor for next check
    divisor += 1

# Print the result of prime check
if is_prime and n > 1:
    print(n, "is a prime number.")
else:
    print(n, "is not a prime number.")