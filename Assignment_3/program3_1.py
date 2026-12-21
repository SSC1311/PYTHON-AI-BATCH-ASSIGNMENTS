
# Assignment 3 - Q1: What is a user defined function? Write a function to accept two numbers and return their multiplication.

def Multiply(No1, No2):
    iResult = No1 * No2
    return iResult


def main():
    iValue1 = int(input("Enter first number: "))
    iValue2 = int(input("Enter second number: "))

    iRet = Multiply(iValue1, iValue2)

    print("Multiplication is:", iRet)


if __name__ == "__main__":
    main()
