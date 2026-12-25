# Assignment 15 - Question 6
# Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

def main():
    Numbers = [10, 25, 5, 40, 15]

    Minimum = reduce(lambda No1, No2: No1 if No1 < No2 else No2, Numbers)

    print("Minimum Element:", Minimum)


if __name__ == "__main__":
    main()

