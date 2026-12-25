# Assignment 14 - Question 2
# Write a lambda function which accepts one number and returns cube of that number.

Cube = lambda No: No * No * No

Value = int(input("Enter number: "))

Ret = Cube(Value)

print("Cube is:", Ret)