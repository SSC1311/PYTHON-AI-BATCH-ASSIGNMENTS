# Assignment 12 - Question 4: Write a program which accepts one number and prints that many numbers starting from 1.

def Display(No):
    for i in range(1, No + 1):
        print(i, end=" ")

def main():
    print("Enter a number:")
    value = int(input())

    Display(value)

if __name__ == "__main__":
    main()