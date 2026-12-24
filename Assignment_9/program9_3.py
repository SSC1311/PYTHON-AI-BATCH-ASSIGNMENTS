# Assignment 9 - Question 3
# Write a program which accepts one number and prints square of that number.

def Square(No):
    Result = No * No
    print("Square is:", Result)

def main():
    Value = int(input("Enter a number: "))
    Square(Value)

if __name__ == "__main__":
    main()