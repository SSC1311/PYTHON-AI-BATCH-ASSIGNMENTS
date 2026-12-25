# Assignment 11 - Question 4
# Write a program which accepts one number and prints reverse of that number.

def main():
    num = int(input("Enter a number: "))

    reverse = 0
    temp = abs(num)

    while temp > 0:
        digit = temp % 10
        reverse = (reverse * 10) + digit
        temp = temp // 10

    if num < 0:
        reverse = -reverse

    print("Reverse:", reverse)


if __name__ == "__main__":
    main()