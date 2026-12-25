# Assignment 14 - Question 6
# Write a lambda function which accepts one number and returns True if number is odd otherwise False.

Odd = lambda No: No % 2 != 0

Value = int(input("Enter number: "))

Ret = Odd(Value)

print(Ret)