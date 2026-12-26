## To Check First Character is Vowel or Not !

ch = input().strip()[0]

# code here
if ch in "aeiouAEIOU":
    print("true", end="")
else:
    print("false", end="")