#!/usr/bin/env python3

# Get input from the user
number = input("Enter a number: ")

# Convert the input string to an integer
number = int(number)

# Check if the number is even or odd using the modulo operator
# If a number divided by 2 has a remainder of 0, it's even
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
