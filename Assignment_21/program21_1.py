# Assignment 21 - Q1: Design a Python application that creates two threads named Prime and NonPrime. 
#                     Both threads should accept a list of integers. The Prime thread should display all prime numbers from the list. 
#                     The NonPrime thread should display all non-prime numbers from the list.

import threading

######################################################################
#
# Function Name : IsPrime
# Input         : Number
# Output        : Boolean
# Description   : It checks whether the given number is prime or not.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def IsPrime(No):
    if No <= 1:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True


######################################################################
#
# Function Name : DisplayPrime
# Input         : List of integers
# Output        : Displays prime numbers
# Description   : It displays all prime numbers from the given list.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def DisplayPrime(Arr):
    print("Prime Numbers : ")

    for No in Arr:
        if IsPrime(No):
            print(No, end=" ")

    print()


######################################################################
#
# Function Name : DisplayNonPrime
# Input         : List of integers
# Output        : Displays non-prime numbers
# Description   : It displays all non-prime numbers from the given list.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def DisplayNonPrime(Arr):
    print("Non-Prime Numbers : ")

    for No in Arr:
        if not IsPrime(No):
            print(No, end=" ")

    print()


######################################################################
#
# Function Name : main
# Input         : None
# Output        : Displays prime and non-prime numbers using threads.
# Description   : It creates two threads named Prime and NonPrime.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    PrimeThread = threading.Thread(target=DisplayPrime, args=(Data,), name="Prime")

    NonPrimeThread = threading.Thread(target=DisplayNonPrime, args=(Data,), name="NonPrime")

    PrimeThread.start()
    NonPrimeThread.start()

    PrimeThread.join()
    NonPrimeThread.join()


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()