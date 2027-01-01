# Assignment 16 - Question 3: Write a program which contains one function named as Add() which accepts two numbers from user and return addition of that two numbers.

def Add(No1, No2):
    Ans = No1 + No2
    return Ans


def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    Ret = Add(No1, No2)

    print("Addition is : ", Ret)


if __name__ == "__main__":
    main()


# Input : 11 5
# Output : 16