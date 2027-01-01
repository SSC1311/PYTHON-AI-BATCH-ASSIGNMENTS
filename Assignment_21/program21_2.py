# Assignment 21 - Q2: Design a Python application that creates two threads. Thread 1 should calculate and display the maximum element 
#                     from a list. Thread 2 should calculate and display the minimum element from the same list. The list should be accepted from the user.

import threading

######################################################################
#
# Function Name : DisplayMaximum
# Input         : List of integers
# Output        : Displays maximum element
# Description   : It calculates and displays the maximum element
#                 from the given list.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def DisplayMaximum(Arr):
    Max = Arr[0]

    for No in Arr:
        if No > Max:
            Max = No

    print("Maximum Element : ", Max)


######################################################################
#
# Function Name : DisplayMinimum
# Input         : List of integers
# Output        : Displays minimum element
# Description   : It calculates and displays the minimum element
#                 from the given list.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def DisplayMinimum(Arr):
    Min = Arr[0]

    for No in Arr:
        if No < Min:
            Min = No

    print("Minimum Element : ", Min)


######################################################################
#
# Function Name : main
# Input         : None
# Output        : Displays maximum and minimum elements using threads.
# Description   : It creates two threads to calculate maximum and
#                 minimum elements from the same list.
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

    MaxThread = threading.Thread(target=DisplayMaximum, args=(Data,))

    MinThread = threading.Thread(target=DisplayMinimum, args=(Data,))

    MaxThread.start()
    MinThread.start()

    MaxThread.join()
    MinThread.join()


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()