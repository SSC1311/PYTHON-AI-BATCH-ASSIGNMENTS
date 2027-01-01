import Arithmetic

###########################################################################
#
#  Function Name : main
#  Input         : void
#  Output        : Integer
#  Description   : Entry point of the program. It accepts two numbers
#                  and performs arithmetic operations using Arithmetic
#                  module.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    Result = Arithmetic.Add(No1, No2)
    print("Addition is : ", Result)

    Result = Arithmetic.Sub(No1, No2)
    print("Subtraction is : ", Result)

    Result = Arithmetic.Mult(No1, No2)
    print("Multiplication is : ", Result)

    Result = Arithmetic.Div(No1, No2)
    print("Division is : ", Result)


if __name__ == "__main__":
    main()