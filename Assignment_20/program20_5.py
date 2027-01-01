#######################################################################
#
#  Function Name : Thread1
#  Input         : None
#  Output        : Displays numbers from 1 to 50
#  Description   : Displays numbers in ascending order
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

import threading

def Thread1():

    for i in range(1, 51):
        print("Thread1 :", i)


#######################################################################
#
#  Function Name : Thread2
#  Input         : None
#  Output        : Displays numbers from 50 to 1
#  Description   : Displays numbers in descending order
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def Thread2():

    for i in range(50, 0, -1):
        print("Thread2 :", i)


#######################################################################
#
#  Function Name : main
#  Input         : None
#  Output        : Executes Thread1 followed by Thread2
#  Description   : Uses join() for thread synchronization
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    FirstThread = threading.Thread(target=Thread1, name="Thread1")

    SecondThread = threading.Thread(target=Thread2, name="Thread2")

    FirstThread.start()
    FirstThread.join()

    SecondThread.start()
    SecondThread.join()


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()