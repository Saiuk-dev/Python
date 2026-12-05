# Membership operators = used to test whether a value or variable is found in a sequence
#(string, list, tuple, set, or dictionary) I
#1. in
#2. not in

word = "SAI"

letter = input("Guess a letter in the Word")

if letter in word:
    print(f"There's a {letter}")
else:
    print(f"{letter} was not found")
