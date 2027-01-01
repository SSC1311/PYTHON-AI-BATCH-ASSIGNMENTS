#######################################################################
#
# Function Name : main
# Input         : Two integers
# Output        : Integer
# Description   : Accepts two numbers and returns their multiplication
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    Multiply = lambda No1, No2: No1 * No2

    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Enter second number : "))

    iRet = Multiply(iValue1, iValue2)

    print("Multiplication is :", iRet)


#######################################################################
#
# Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()