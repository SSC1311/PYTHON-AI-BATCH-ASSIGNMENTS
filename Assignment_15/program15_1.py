# Assignment 15 - Question 1
# Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

def main():
    Numbers = [1, 2, 3, 4, 5]

    Square = list(map(lambda No: No * No, Numbers))

    print("Squares:", Square)


if __name__ == "__main__":
    main()

