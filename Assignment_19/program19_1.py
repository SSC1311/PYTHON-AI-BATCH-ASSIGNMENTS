#######################################################################
#
# Function Name : main
# Input         : Integer
# Output        : Integer
# Description   : Accepts one number and calculates its power of two
# Date          : 01/01/2027
# Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    Power = lambda No: No ** 2

    iValue = int(input("Enter number : "))

    iRet = Power(iValue)

    print("Power of two is :", iRet)


#######################################################################
#
# Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()