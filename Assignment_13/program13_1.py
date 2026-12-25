# Assignment 13 - Question 1: Write a program which accepts length and width of rectangle and prints area.

def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    area = length * width

    print("Area of Rectangle:", area)


if __name__ == "__main__":
    main()