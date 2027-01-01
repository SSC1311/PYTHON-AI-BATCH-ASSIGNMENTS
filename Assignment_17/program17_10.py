###########################################################################
#
#  Function Name : SumDigits
#  Input         : One number
#  Output        : Addition of digits
#  Description   : This function calculates the addition of all
#                  digits present in a given number.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def SumDigits(No):
    Sum = 0

    No = abs(No)

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum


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

    Result = SumDigits(Value)

    print("Addition of digits is : ", Result)


if __name__ == "__main__":
    main()