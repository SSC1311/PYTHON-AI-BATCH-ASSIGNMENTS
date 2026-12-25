# Assignment 12 - Question 1: Write a program which accepts one character and checks whether it is vowel or consonant.

def ChkVowel(char):
    if char.lower() in ('a', 'e', 'i', 'o', 'u'):
        print("Vowel")
    else:
        print("Consonant")

def main():
    print("Enter a character:")
    ch = input()

    ChkVowel(ch)

if __name__ == "__main__":
    main()