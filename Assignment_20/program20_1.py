#######################################################################
#
#  Function Name : Even
#  Input         : None
#  Output        : First 10 even numbers
#  Description   : Displays first 10 even numbers using a thread
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

import threading

def Even():
    for i in range(1, 11):
        print("Even Number :", i * 2)


#######################################################################
#
#  Function Name : Odd
#  Input         : None
#  Output        : First 10 odd numbers
#  Description   : Displays first 10 odd numbers using a thread
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def Odd():
    for i in range(1, 11):
        print("Odd Number :", (i * 2) - 1)


#######################################################################
#
#  Function Name : main
#  Input         : None
#  Output        : Executes Even and Odd threads
#  Description   : Creates and executes two independent threads
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    EvenThread = threading.Thread(target=Even, name="Even")
    OddThread = threading.Thread(target=Odd, name="Odd")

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