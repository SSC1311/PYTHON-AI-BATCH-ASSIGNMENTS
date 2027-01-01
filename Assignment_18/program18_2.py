# Assignment 18 - Question 2
# Write a program which accept N numbers from user and store it into List.
# Return Maximum number from that List.


############################################################
#
#  Function Name : Maximum
#  Input         : List of numbers
#  Output        : Maximum number
#  Description   : It returns the maximum number from
#                  the given List.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
############################################################

def Maximum(Arr):
    Max = Arr[0]

    for Value in Arr:
        if Value > Max:
            Max = Value

    return Max


############################################################
#
#  Function Name : main
#  Input         : None
#  Output        : Maximum number from List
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

    Ret = Maximum(Arr)

    print("Maximum number is : ", Ret)


if __name__ == "__main__":
    main()

