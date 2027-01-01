# Assignment 21 - Q3: Design a Python application where multiple threads update a shared variable. Use a Lock to avoid race conditions. 
#                     Each thread should increment the shared counter multiple times. Display the final value of the counter after all 
#                     threads complete execution.

import threading

Counter = 0

######################################################################
#
# Function Name : IncrementCounter
# Input         : Lock object and number of iterations
# Output        : Updates shared counter
# Description   : It increments the shared counter multiple times
#                 using a Lock to avoid race conditions.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def IncrementCounter(Lock, Iterations):
    global Counter

    for i in range(Iterations):
        Lock.acquire()

        Counter = Counter + 1

        Lock.release()


######################################################################
#
# Function Name : main
# Input         : None
# Output        : Displays final value of shared counter.
# Description   : It creates multiple threads which update the
#                 shared counter using a Lock.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def main():
    global Counter

    Lock = threading.Lock()

    NoOfThreads = 5
    Iterations = 100000

    Threads = []

    for i in range(NoOfThreads):
        T = threading.Thread(target=IncrementCounter, args=(Lock, Iterations))

        Threads.append(T)
        T.start()

    for T in Threads:
        T.join()

    print("Final Counter Value : ", Counter)


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()