"""
Count Vowels
Count vowels in a string.
Example: Input: education -> Vowels = 5
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

text = input("Enter a word: ").lower()
count = sum(1 for ch in text if ch in "aeiou")
print("Vowels =", count)
