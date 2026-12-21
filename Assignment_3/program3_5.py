
# Assignment 3 - Q5: What is the difference between print() and return? Explain with function example.

# Function using print()
def AddPrint(No1, No2):
    iResult = No1 + No2
    print("Addition is:", iResult)


# Function using return
def AddReturn(No1, No2):
    iResult = No1 + No2
    return iResult


def main():
    print("Using print():")
    iRet = AddPrint(10, 20)
    print("Returned value:", iRet)

    print("\nUsing return:")
    iRet = AddReturn(10, 20)
    print("Returned value:", iRet)


if __name__ == "__main__":
    main()
