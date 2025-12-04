# Get input from the user
number = int(input("Enter a number: "))

# Check if the number is even or odd using modulo operator
# If number % 2 equals 0, it's even; otherwise, it's odd
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
