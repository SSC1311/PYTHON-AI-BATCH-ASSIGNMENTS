###########################################################################
#
#  Function Name : SumFactors
#  Input         : One number
#  Output        : Addition of factors
#  Description   : This function calculates the addition of all proper
#                  factors of a given number.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def SumFactors(No):
    Sum = 0

    if No <= 0:
        return Sum

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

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

    Result = SumFactors(Value)

    print("Addition of factors is : ", Result)


if __name__ == "__main__":
    main()