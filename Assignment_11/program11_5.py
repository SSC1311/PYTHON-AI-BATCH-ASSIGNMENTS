# Assignment 11 - Question 5
# Write a program which accepts one number and checks whether it is palindrome or not.

def main():
    num = int(input("Enter a number: "))

    temp = num
    reverse = 0

    while temp > 0:
        digit = temp % 10
        reverse = (reverse * 10) + digit
        temp = temp // 10

    if num == reverse:
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()