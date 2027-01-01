# Assignment 16 - Question 2: Write a program which contains one function named as ChkNum() which accepts one parameter as number. If number is even then it should display "Even number" otherwise display "Odd number" on console.

def ChkNum(No):
    if No % 2 == 0:
        print("Even number")
    else:
        print("Odd number")


def main():
    print("Enter a number : ")
    No = int(input())

    ChkNum(No)


if __name__ == "__main__":
    main()


# Input : 11
# Output : Odd number

# Input : 8
# Output : Even number