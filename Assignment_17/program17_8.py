###########################################################################
#
#  Function Name : Display
#  Input         : One number
#  Output        : Right-angled number triangle
#  Description   : This function displays a right-angled triangle
#                  containing numbers from 1 to the current row number.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Display(No):
    for i in range(1, No + 1):
        for j in range(1, i + 1):
            print(j, end = " ")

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