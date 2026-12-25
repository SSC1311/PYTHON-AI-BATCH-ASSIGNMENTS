# Assignment 12 - Question 3: Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Arithmetic(No1, No2):
    print("Addition:", No1 + No2)
    print("Subtraction:", No1 - No2)
    print("Multiplication:", No1 * No2)

    if No2 != 0:
        print("Division:", No1 / No2)
    else:
        print("Division: Not possible (division by zero)")

def main():
    print("Enter first number:")
    value1 = int(input())

    print("Enter second number:")
    value2 = int(input())

    Arithmetic(value1, value2)

if __name__ == "__main__":
    main()