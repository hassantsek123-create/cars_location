#!/usr/bin/env python3
"""Version 2: Bitwise AND operator approach"""

number = int(input("Enter a number: "))

if number & 1:
    print(f"{number} is odd")
else:
    print(f"{number} is even")
