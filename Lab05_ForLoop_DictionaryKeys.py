# Lab05_ForLoop_DictionaryKeys.py
# Title: For Loop over Dictionary Keys
# Purpose: Demonstrates looping over the keys of a dictionary to print key-value pairs.

# Define a dictionary of student scores
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}

# Iterate over each key in the dictionary
for student in scores:
    # Print the student's name and corresponding score
    print("Student:", student, "Score:", scores[student])