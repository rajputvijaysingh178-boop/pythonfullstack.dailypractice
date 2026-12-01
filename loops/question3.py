# Ask the user for a word, then use a for loop to count how many vowels (a, e, i, o, u) it contains.
word=input("enter a word")
vowel=0
for letter in word:
    if letter is not "aeiou":
        word +=1
print(vowel)