# Assignment 16 - Question 8: Write a program which accept number from user and print that number of "*" on screen.

def Display(No):
    for i in range(No):
        print("*", end=" ")


def main():
    print("Enter a number : ")
    No = int(input())

    Display(No)


if __name__ == "__main__":
    main()


# Input : 5
# Output : * * * * *