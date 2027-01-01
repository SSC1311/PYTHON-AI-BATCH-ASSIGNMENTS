from functools import reduce


#######################################################################
#
# Function Name : main
# Input         : List of integers
# Output        : Addition of squares of even numbers
# Description   : Uses filter(), map() and reduce() to filter even
#                 numbers, calculate their squares and return their sum.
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

    FilterData = list(filter(lambda No: (No % 2) == 0, Data))

    print("List after filter :", FilterData)

    MapData = list(map(lambda No: No * No, FilterData))

    print("List after map :", MapData)

    if len(MapData) > 0:
        iRet = reduce(lambda No1, No2: No1 + No2, MapData)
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