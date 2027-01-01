#######################################################################
#
#  Function Name : EvenList
#  Input         : List of integers
#  Output        : Even elements and their sum
#  Description   : Extracts even elements and calculates their sum
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

import threading

def EvenList(Data):

    Sum = 0

    print("Even Elements are :")

    for i in Data:
        if i % 2 == 0:
            print(i)
            Sum = Sum + i

    print("Sum of Even Elements :", Sum)


#######################################################################
#
#  Function Name : OddList
#  Input         : List of integers
#  Output        : Odd elements and their sum
#  Description   : Extracts odd elements and calculates their sum
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def OddList(Data):

    Sum = 0

    print("Odd Elements are :")

    for i in Data:
        if i % 2 != 0:
            print(i)
            Sum = Sum + i

    print("Sum of Odd Elements :", Sum)


#######################################################################
#
#  Function Name : main
#  Input         : List of integers from user
#  Output        : Executes EvenList and OddList threads
#  Description   : Creates and executes two concurrent threads
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    print("Enter the elements :")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    EvenThread = threading.Thread(target=EvenList, args=(Data,), name="EvenList")

    OddThread = threading.Thread(target=OddList, args=(Data,), name="OddList")

    EvenThread.start()
    OddThread.start()

    EvenThread.join()
    OddThread.join()


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()