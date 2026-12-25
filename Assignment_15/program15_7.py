# Assignment 15 - Question 7
# Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

def main():
    Names = ["Python", "Java", "Machine", "AI", "Programming"]

    Result = list(filter(lambda Name: len(Name) > 5, Names))

    print("Strings:", Result)


if __name__ == "__main__":
    main()

