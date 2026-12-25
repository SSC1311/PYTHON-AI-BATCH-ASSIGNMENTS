# Assignment 15 - Question 9
# Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

def main():
    Numbers = [1, 2, 3, 4, 5]

    Product = reduce(lambda No1, No2: No1 * No2, Numbers)

    print("Product:", Product)


if __name__ == "__main__":
    main()
