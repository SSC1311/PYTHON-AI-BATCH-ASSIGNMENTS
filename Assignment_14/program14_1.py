# Assignment 14 - Question 1
# Write a lambda function which accepts one number and returns square of that number.

Square = lambda No: No * No

Value = int(input("Enter number: "))

Ret = Square(Value)

print("Square is:", Ret)