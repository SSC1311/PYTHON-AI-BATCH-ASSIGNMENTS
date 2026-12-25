# Assignment 14 - Question 7
# Write a lambda function which accepts one number and returns True if divisible by 5.

Divisible = lambda No: No % 5 == 0

Value = int(input("Enter number: "))

Ret = Divisible(Value)

print(Ret)