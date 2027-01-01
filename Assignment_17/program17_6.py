###########################################################################
#
#  Function Name : Display
#  Input         : One number
#  Output        : Inverted right-angled star pattern
#  Description   : This function displays an inverted triangle pattern
#                  using stars.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Display(No):
    for i in range(No, 0, -1):
        for j in range(i):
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