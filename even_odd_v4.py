#!/usr/bin/env python3
"""Version 4: Using divmod() function"""

number = int(input("Enter a number: "))

quotient, remainder = divmod(number, 2)

if remainder == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
