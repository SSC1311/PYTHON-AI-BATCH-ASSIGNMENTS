###########################################################################
#
#  Function Name : CheckPrime
#  Input         : One number
#  Output        : Boolean value
#  Description   : This function checks whether a given number is
#                  prime or not.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def CheckPrime(No):
    if No <= 1:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True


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

    Result = CheckPrime(Value)

    if Result == True:
        print("It is Prime Number")
    else:
        print("It is Not a Prime Number")


if __name__ == "__main__":
    main()