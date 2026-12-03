# Q24: Write a function to count vowels in a given string
def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")

text = input("Enter a string: ")
print("Vowel count:", count_vowels(text))
