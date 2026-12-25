# Assignment 13 - Question 3: Write a program which accepts one number and checks whether it is perfect number or not.

def main():
    num = int(input("Enter number: "))

    sum = 0

    for i in range(1, num):
        if num % i == 0:
            sum = sum + i

    if sum == num and num > 0:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


if __name__ == "__main__":
    main()