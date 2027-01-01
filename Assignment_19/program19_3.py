from functools import reduce


#######################################################################
#
# Function Name : main
# Input         : List of integers
# Output        : Product of filtered and modified numbers
# Description   : Uses filter(), map() and reduce() to filter numbers
#                 between 70 and 90, increase them by 10 and calculate
#                 their product.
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

    FilterData = list(filter(lambda No: (No >= 70) and (No <= 90), Data))

    print("List after filter :", FilterData)

    MapData = list(map(lambda No: No + 10, FilterData))

    print("List after map :", MapData)

    if len(MapData) > 0:
        iRet = reduce(lambda No1, No2: No1 * No2, MapData)
        print("Output of reduce :", iRet)
    else:
        print("No elements available for reduce")


#######################################################################
#
# Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()