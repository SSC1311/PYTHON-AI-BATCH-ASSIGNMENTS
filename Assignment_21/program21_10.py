# Assignment 21 - Q10: Design a Python application that creates two threads. Thread 1 should compute the sum of elements from a list. 
#                      Thread 2 should compute the product of elements from the same list. Return the results to the main thread and 
#                      display them.

import threading

######################################################################
#
# Function Name : CalculateSum
# Input         : List of integers and result dictionary
# Output        : Stores sum in result dictionary
# Description   : It calculates the sum of all elements from
#                 the given list and returns the result.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def CalculateSum(Arr, Result):
    Sum = 0

    for No in Arr:
        Sum = Sum + No

    Result["Sum"] = Sum


######################################################################
#
# Function Name : CalculateProduct
# Input         : List of integers and result dictionary
# Output        : Stores product in result dictionary
# Description   : It calculates the product of all elements from
#                 the given list and returns the result.
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
######################################################################

def CalculateProduct(Arr, Result):
    Product = 1

    for No in Arr:
        Product = Product * No

    Result["Product"] = Product


######################################################################
#
# Function Name : main
# Input         : None
# Output        : Displays sum and product of list elements.
# Description   : It creates two threads to calculate sum and
#                 product and retrieves their results.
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

    Result = {}

    SumThread = threading.Thread(target=CalculateSum, args=(Data, Result))

    ProductThread = threading.Thread(target=CalculateProduct, args=(Data, Result))

    SumThread.start()
    ProductThread.start()

    SumThread.join()
    ProductThread.join()

    print("Sum of Elements : ", Result["Sum"])

    print("Product of Elements : ", Result["Product"])


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()