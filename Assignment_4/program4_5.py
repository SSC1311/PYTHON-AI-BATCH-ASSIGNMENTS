# Assignment 4 - Q5: Demonstrate how id() works when a string is modified.

str1 = "Python"

print("String:", str1)
print("ID Before Modification:", id(str1))

str1 = str1 + "3"

print("String:", str1)
print("ID After Modification:", id(str1))