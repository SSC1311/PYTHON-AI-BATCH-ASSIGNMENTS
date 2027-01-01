# Assignment 18 - Question 1
# Write a program which accept N numbers from user and store it into List.
# Return addition of all elements from that List.


############################################################
#
#  Function Name : Addition
#  Input         : List of numbers
#  Output        : Addition of all elements
#  Description   : It returns the addition of all elements
#                  from the given List.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
############################################################

def Addition(Arr):
    Sum = 0

    for Value in Arr:
        Sum = Sum + Value

    return Sum


############################################################
#
#  Function Name : main
#  Input         : None
#  Output        : Addition of List elements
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

    Ret = Addition(Arr)

    print("Addition of all elements is : ", Ret)


if __name__ == "__main__":
    main()


