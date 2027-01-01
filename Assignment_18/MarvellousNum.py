# Assignment 18 - Question 5
# Create a user defined module named MarvellousNum.
# Define ChkPrime() function to check whether a number is prime or not.


############################################################
#
#  Function Name : ChkPrime
#  Input         : Number
#  Output        : Boolean value
#  Description   : It checks whether the given number is
#                  prime or not.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
############################################################

def ChkPrime(No):
    if No <= 1:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True