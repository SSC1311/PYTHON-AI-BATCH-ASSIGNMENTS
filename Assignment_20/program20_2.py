#######################################################################
#
#  Function Name : EvenFactor
#  Input         : Integer number
#  Output        : Even factors and their sum
#  Description   : Identifies even factors and calculates their sum
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

import threading

def EvenFactor(Number):

    Sum = 0

    print("Even Factors are :")

    for i in range(1, Number + 1):
        if Number % i == 0 and i % 2 == 0:
            print(i)
            Sum = Sum + i

    print("Sum of Even Factors :", Sum)


#######################################################################
#
#  Function Name : OddFactor
#  Input         : Integer number
#  Output        : Odd factors and their sum
#  Description   : Identifies odd factors and calculates their sum
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def OddFactor(Number):

    Sum = 0

    print("Odd Factors are :")

    for i in range(1, Number + 1):
        if Number % i == 0 and i % 2 != 0:
            print(i)
            Sum = Sum + i

    print("Sum of Odd Factors :", Sum)


#######################################################################
#
#  Function Name : main
#  Input         : Integer number from user
#  Output        : Executes EvenFactor and OddFactor threads
#  Description   : Creates two threads and waits for completion
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    Value = int(input("Enter a number : "))

    EvenThread = threading.Thread(target=EvenFactor, args=(Value,), name="EvenFactor")

    OddThread = threading.Thread(target=OddFactor, args=(Value,), name="OddFactor")

    EvenThread.start()
    OddThread.start()

    EvenThread.join()
    OddThread.join()

    print("Exit from main")


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()