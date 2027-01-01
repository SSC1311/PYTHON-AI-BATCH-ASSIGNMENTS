from functools import reduce


#######################################################################
#
# Function Name : ChkPrime
# Input         : Integer
# Output        : Boolean
# Description   : Accepts a number and checks whether it is prime
#                 or not.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
#######################################################################

def ChkPrime(No):

    if No <= 1:
        return False

    for iCnt in range(2, No):

        if (No % iCnt) == 0:
            return False

    return True


#######################################################################
#
# Function Name : main
# Input         : List of integers
# Output        : Maximum number from the modified prime numbers
# Description   : Uses filter(), map() and reduce() to filter prime
#                 numbers, multiply each number by 2 and find maximum.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    print("Enter number of elements : ")
    iSize = int(input())

    Data = []

    print("Enter elements : ")

    for iCnt in range(iSize):
        iValue = int(input())
        Data.append(iValue)

    print("Input List :", Data)

    FilterData = list(filter(ChkPrime, Data))

    print("List after filter :", FilterData)

    MapData = list(map(lambda No: No * 2, FilterData))

    print("List after map :", MapData)

    if len(MapData) > 0:
        iRet = reduce(lambda No1, No2: No1 if No1 > No2 else No2, MapData)
        print("Output of reduce :", iRet)
    else:
        print("No prime numbers available")


#######################################################################
#
# Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()