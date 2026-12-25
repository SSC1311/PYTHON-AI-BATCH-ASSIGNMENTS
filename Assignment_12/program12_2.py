# Assignment 12 - Question 2: Write a program which accepts one number and prints its factors.

def DisplayFactors(No):
    for i in range(1, No + 1):
        if No % i == 0:
            print(i, end=" ")

def main():
    print("Enter a number:")
    value = int(input())

    DisplayFactors(value)

if __name__ == "__main__":
    main()