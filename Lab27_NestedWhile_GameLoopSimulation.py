# Lab27_NestedWhile_GameLoopSimulation.py
# Title: Nested While Loop - Game Loop Simulation
# Purpose: Simulates a simple game loop with nested while loops representing rounds and turns.

# Total rounds for the game simulation
total_rounds = 3
current_round = 1

# Outer loop to simulate game rounds
while current_round <= total_rounds:
    print(f"Round {current_round} Start")
    turn = 1
    total_turns = 4
    # Inner loop to simulate turns within a round
    while turn <= total_turns:
        # Print current turn information
        print(f"  Turn {turn}: Player makes a move")
        turn += 1  # Increment turn counter
    print(f"Round {current_round} End\n")
    current_round += 1  # Move to the next round