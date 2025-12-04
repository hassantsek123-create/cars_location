#!/usr/bin/env python3
"""Version 3: Function-based approach with ternary operator"""

def check_even_odd(num):
    return "even" if num % 2 == 0 else "odd"

number = int(input("Enter a number: "))
result = check_even_odd(number)
print(f"{number} is {result}")
