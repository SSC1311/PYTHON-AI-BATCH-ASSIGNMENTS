# Assignment 14 - Question 5
# Write a lambda function which accepts one number and returns True if number is even otherwise False.

Even = lambda No: No % 2 == 0

Value = int(input("Enter number: "))

Ret = Even(Value)

print(Ret)