# Assignment 13 - Question 4: Write a program which accepts one number and prints binary equivalent.

def main():
    num = int(input("Enter number: "))

    binary = bin(num)

    print("Binary Equivalent:", binary[2:])


if __name__ == "__main__":
    main()