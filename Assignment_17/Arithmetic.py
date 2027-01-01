###########################################################################
#
#  Function Name : Add
#  Input         : Two numbers
#  Output        : Addition of two numbers
#  Description   : This function performs addition of two numbers.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Add(No1, No2):
    return No1 + No2


###########################################################################
#
#  Function Name : Sub
#  Input         : Two numbers
#  Output        : Subtraction of two numbers
#  Description   : This function performs subtraction of two numbers.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Sub(No1, No2):
    return No1 - No2


###########################################################################
#
#  Function Name : Mult
#  Input         : Two numbers
#  Output        : Multiplication of two numbers
#  Description   : This function performs multiplication of two numbers.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Mult(No1, No2):
    return No1 * No2


###########################################################################
#
#  Function Name : Div
#  Input         : Two numbers
#  Output        : Division of two numbers
#  Description   : This function performs division of two numbers.
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
###########################################################################

def Div(No1, No2):
    if No2 == 0:
        return "Division by zero is not possible"

    return No1 / No2