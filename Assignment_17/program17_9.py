###########################################################################
#
#  Function Name : CountDigits
#  Input         : One number
#  Output        : Number of digits
#  Description   : This function counts the total number of digits
#                  present in a given number.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def CountDigits(No):
    Count = 0

    No = abs(No)

    if No == 0:
        return 1

    while No > 0:
        Count = Count + 1
        No = No // 10

    return Count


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

    Result = CountDigits(Value)

    print("Number of digits are : ", Result)


if __name__ == "__main__":
    main()