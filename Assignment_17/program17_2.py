###########################################################################
#
#  Function Name : Display
#  Input         : One number
#  Output        : Square star pattern
#  Description   : This function displays a square pattern of stars.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Display(No):
    for i in range(No):
        for j in range(No):
            print("*", end = " ")

        print()


###########################################################################
#
#  Function Name : main
#  Input         : void
#  Output        : Integer
#  Description   : Entry point of the program.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def main():
    print("Enter a number : ")
    Value = int(input())

    Display(Value)


if __name__ == "__main__":
    main()