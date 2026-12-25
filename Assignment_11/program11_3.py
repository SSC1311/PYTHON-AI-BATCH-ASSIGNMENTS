# Assignment 11 - Question 3
# Write a program which accepts one number and prints sum of digits.

def main():
    num = int(input("Enter a number: "))

    sum = 0
    num = abs(num)

    while num > 0:
        digit = num % 10
        sum = sum + digit
        num = num // 10

    print("Sum of digits:", sum)


if __name__ == "__main__":
    main()