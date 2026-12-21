
# Assignment 3 - Q6: Write a program to display data type, memory address and size in bytes of a variable entered by the user.

import sys
import ast

def main():
    Value = input("Enter a value: ")

    try:
        Value = ast.literal_eval(Value)
    except (ValueError, SyntaxError):
        pass

    print("Data Type:", type(Value))
    print("Memory Address:", id(Value))
    print("Size in Bytes:", sys.getsizeof(Value))


if __name__ == "__main__":
    main()
