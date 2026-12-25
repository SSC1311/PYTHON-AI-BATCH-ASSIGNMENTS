# Assignment 15 - Question 4
# Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

def main():
    Numbers = [1, 2, 3, 4, 5]

    Sum = reduce(lambda No1, No2: No1 + No2, Numbers)

    print("Addition:", Sum)


if __name__ == "__main__":
    main()

