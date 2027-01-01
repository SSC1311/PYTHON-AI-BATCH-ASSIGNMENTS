# Assignment 18 - Question 3
# Write a program which accept N numbers from user and store it into List.
# Return Minimum number from that List.


############################################################
#
#  Function Name : Minimum
#  Input         : List of numbers
#  Output        : Minimum number
#  Description   : It returns the minimum number from
#                  the given List.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
############################################################

def Minimum(Arr):
    Min = Arr[0]

    for Value in Arr:
        if Value < Min:
            Min = Value

    return Min


############################################################
#
#  Function Name : main
#  Input         : None
#  Output        : Minimum number from List
#  Description   : It accepts N numbers from user and
#                  stores them into a List.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
############################################################

def main():
    Arr = []

    print("Enter number of elements : ")
    Size = int(input())

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Arr.append(No)

    Ret = Minimum(Arr)

    print("Minimum number is : ", Ret)


if __name__ == "__main__":
    main()
