# Assignment 2 
# Question 4: Demonstrate the use of getsizeof() to find the memory size of different data types.

import sys

a = 10
b = 10.5
c = "Hello"
d = [10, 20, 30]

print("Memory size of integer:", sys.getsizeof(a), "bytes")
print("Memory size of float:", sys.getsizeof(b), "bytes")
print("Memory size of string:", sys.getsizeof(c), "bytes")
print("Memory size of list:", sys.getsizeof(d), "bytes")