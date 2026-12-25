# Assignment 15 - Question 3
# Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

def main():
    Numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    Odd = list(filter(lambda No: No % 2 != 0, Numbers))

    print("Odd Numbers:", Odd)


if __name__ == "__main__":
    main()

