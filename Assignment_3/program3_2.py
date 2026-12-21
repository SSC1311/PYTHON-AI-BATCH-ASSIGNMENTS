
# Assignment 3 - Q2: What is the difference between function with parameters and function without parameters? Give one example of each.

# Function with parameters
def Add(No1, No2):
    iResult = No1 + No2
    print("Addition is:", iResult)


# Function without parameters
def Display():
    print("Welcome to Python Programming")


def main():
    Add(10, 20)

    Display()


if __name__ == "__main__":
    main()
