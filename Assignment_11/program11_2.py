# Assignment 11 - Question 2
# Write a program which accepts one number and prints count of digits in that number.

def main():
    num = int(input("Enter a number: "))

    count = 0
    num = abs(num)

    if num == 0:
        count = 1
    else:
        while num > 0:
            num = num // 10
            count = count + 1

    print("Count of digits:", count)


if __name__ == "__main__":
    main()