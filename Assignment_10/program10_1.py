# Assignment 10 - Question 1
# Write a program which accepts one number and prints multiplication table of that number.

def DisplayTable(No):
    for i in range(1, 11):
        print(No * i, end=" ")

def main():
    Value = int(input("Enter number: "))

    DisplayTable(Value)

if __name__ == "__main__":
    main()
