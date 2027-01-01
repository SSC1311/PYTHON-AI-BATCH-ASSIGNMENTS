# Assignment 18 - Question 4
# Write a program which accept N numbers from user and store it into List.
# Accept one another number from user and return frequency of that number from List.


############################################################
#
#  Function Name : Frequency
#  Input         : List of numbers and number to search
#  Output        : Frequency of the given number
#  Description   : It returns the frequency of the given
#                  number from the List.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
############################################################

def Frequency(Arr, No):
    Count = 0

    for Value in Arr:
        if Value == No:
            Count = Count + 1

    return Count


############################################################
#
#  Function Name : main
#  Input         : None
#  Output        : Frequency of the searched number
#  Description   : It accepts N numbers from user, stores
#                  them into a List and searches a number.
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

    print("Enter element to search : ")
    Value = int(input())

    Ret = Frequency(Arr, Value)

    print("Frequency of", Value, "is : ", Ret)


if __name__ == "__main__":
    main()


