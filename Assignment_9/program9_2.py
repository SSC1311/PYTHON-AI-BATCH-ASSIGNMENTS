# Assignment 9 - Question 2
# Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1, "is greater")
    elif No2 > No1:
        print(No2, "is greater")
    else:
        print("Both numbers are equal")

def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    ChkGreater(A, B)

if __name__ == "__main__":
    main()