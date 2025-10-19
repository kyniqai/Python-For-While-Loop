# Lab13_WhileLoop_UserInputSimulation.py
# Title: While Loop Simulating User Input
# Purpose: Demonstrates a while loop that simulates user input by iterating over a predefined list of responses.

# Predefined list simulating user input responses
user_responses = ["yes", "no", "maybe", "exit"]

# Initialize index to simulate reading responses one at a time
index = 0

# Loop until the response "exit" is encountered or list is exhausted
while index < len(user_responses):
    # Get the current simulated response
    response = user_responses[index]
    # Print the simulated user input
    print("User input:", response)
    # Check if the response is "exit"
    if response == "exit":
        # Break the loop if user wants to exit
        break
    # Increment index to move to the next simulated input value
    index += 1