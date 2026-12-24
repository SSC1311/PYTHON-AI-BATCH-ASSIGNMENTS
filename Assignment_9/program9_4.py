# Assignment 9 - Question 4
# Write a program which accepts one number and prints cube of that number.

def Cube(No):
    Result = No * No * No
    print("Cube is:", Result)

def main():
    Value = int(input("Enter a number: "))
    Cube(Value)

if __name__ == "__main__":
    main()