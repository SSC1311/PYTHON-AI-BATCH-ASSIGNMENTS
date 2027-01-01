# Assignment 18 - Question 5
# Write a program which accept N numbers from user and store it into List.
# Return addition of all prime numbers from that List.
# Pass each number to ChkPrime() function from MarvellousNum module.
# Function name from main python file should be ListPrime().


import MarvellousNum


############################################################
#
#  Function Name : ListPrime
#  Input         : List of numbers
#  Output        : Addition of all prime numbers
#  Description   : It passes each number to ChkPrime()
#                  function and returns addition of all
#                  prime numbers from the List.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
############################################################

def ListPrime(Arr):
    Sum = 0

    for Value in Arr:
        Ret = MarvellousNum.ChkPrime(Value)

        if Ret == True:
            Sum = Sum + Value

    return Sum


############################################################
#
#  Function Name : main
#  Input         : None
#  Output        : Addition of all prime numbers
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

    Ret = ListPrime(Arr)

    print("Addition of prime numbers is : ", Ret)


if __name__ == "__main__":
    main()


