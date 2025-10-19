# Lab04_ForLoop_Enumerate.py
# Title: For Loop with Enumerate
# Purpose: Demonstrates using the enumerate() function to get both index and value while iterating over a list.

# Define a list of colors
colors = ["red", "green", "blue"]

# Iterate over the list using enumerate to access both index and color
for index, color in enumerate(colors):
    # Print the index and the color at that index
    print("Index:", index, "Color:", color)