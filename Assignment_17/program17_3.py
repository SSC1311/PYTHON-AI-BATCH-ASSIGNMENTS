###########################################################################
#
#  Function Name : Factorial
#  Input         : One number
#  Output        : Factorial of the number
#  Description   : This function calculates the factorial of a number.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Factorial(No):
    if No < 0:
        return -1

    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact


###########################################################################
#
#  Function Name : main
#  Input         : void
#  Output        : Integer
#  Description   : Entry point of the program.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def main():
    print("Enter a number : ")
    Value = int(input())

    Result = Factorial(Value)

    if Result == -1:
        print("Factorial of negative number is not possible")
    else:
        print("Factorial is : ", Result)


if __name__ == "__main__":
    main()