# Assignment 13 - Question 5: Write a program which accepts marks and displays grade.

def main():
    marks = float(input("Enter marks: "))

    if marks >= 75:
        print("Distinction")

    elif marks >= 60:
        print("First Class")

    elif marks >= 50:
        print("Second Class")

    else:
        print("Fail")


if __name__ == "__main__":
    main()