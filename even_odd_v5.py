#!/usr/bin/env python3
"""Version 5: Lambda function with dictionary lookup"""

is_even_odd = lambda n: {0: "even", 1: "odd"}[n % 2]

number = int(input("Enter a number: "))
print(f"{number} is {is_even_odd(number)}")
