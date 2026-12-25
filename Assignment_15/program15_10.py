# Assignment 15 - Question 10
# Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

def main():
    Numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    Even = list(filter(lambda No: No % 2 == 0, Numbers))

    Count = len(Even)

    print("Count of Even Numbers:", Count)


if __name__ == "__main__":
    main()

