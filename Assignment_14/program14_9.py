# Assignment 14 - Question 9
# Write a lambda function which accepts two numbers and returns multiplication.

Multiplication = lambda No1, No2: No1 * No2

Value1 = int(input("Enter first number: "))
Value2 = int(input("Enter second number: "))

Ret = Multiplication(Value1, Value2)

print("Multiplication is:", Ret)