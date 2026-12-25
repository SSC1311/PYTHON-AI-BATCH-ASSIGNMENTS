# Assignment 14 - Question 8
# Write a lambda function which accepts two numbers and returns addition.

Addition = lambda No1, No2: No1 + No2

Value1 = int(input("Enter first number: "))
Value2 = int(input("Enter second number: "))

Ret = Addition(Value1, Value2)

print("Addition is:", Ret)