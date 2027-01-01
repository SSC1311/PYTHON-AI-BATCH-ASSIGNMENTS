#######################################################################
#
#  Function Name : Small
#  Input         : String
#  Output        : Count of lowercase characters, Thread ID and Name
#  Description   : Counts lowercase characters in the given string
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

import threading

def Small(Data):

    Count = 0

    for i in Data:
        if i.islower():
            Count = Count + 1

    print("Number of Lowercase Characters :", Count)
    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)


#######################################################################
#
#  Function Name : Capital
#  Input         : String
#  Output        : Count of uppercase characters, Thread ID and Name
#  Description   : Counts uppercase characters in the given string
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def Capital(Data):

    Count = 0

    for i in Data:
        if i.isupper():
            Count = Count + 1

    print("Number of Uppercase Characters :", Count)
    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)


#######################################################################
#
#  Function Name : Digits
#  Input         : String
#  Output        : Count of numeric digits, Thread ID and Name
#  Description   : Counts numeric digits in the given string
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def Digits(Data):

    Count = 0

    for i in Data:
        if i.isdigit():
            Count = Count + 1

    print("Number of Digits :", Count)
    print("Thread ID :", threading.get_ident())
    print("Thread Name :", threading.current_thread().name)


#######################################################################
#
#  Function Name : main
#  Input         : String from user
#  Output        : Executes Small, Capital and Digits threads
#  Description   : Creates and executes three independent threads
#  Date          : 01/01/2027
#  Author        : Siddesh Sunil Choudhari
#
#######################################################################

def main():

    Value = input("Enter a string : ")

    SmallThread = threading.Thread(target=Small, args=(Value,), name="Small")

    CapitalThread = threading.Thread(target=Capital, args=(Value,), name="Capital")

    DigitsThread = threading.Thread(target=Digits, args=(Value,), name="Digits")

    SmallThread.start()
    CapitalThread.start()
    DigitsThread.start()

    SmallThread.join()
    CapitalThread.join()
    DigitsThread.join()


#######################################################################
#
#  Entry Point Function
#
#######################################################################

if __name__ == "__main__":
    main()