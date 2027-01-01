# Assignment 16 - Question 10: Write a program which accept name from user and display length of its name.

def DisplayLength(Name):
    Ret = len(Name)
    print("Length of name is : ", Ret)


def main():
    print("Enter your name : ")
    Name = input()

    DisplayLength(Name)


if __name__ == "__main__":
    main()


# Input : Marvellous
# Output : 10