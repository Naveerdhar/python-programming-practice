"""
Palindrome Check (String)
Compare string with its reverse.
Example: Input: madam -> palindrome
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

text = input("Enter a word: ").lower()
print(text, "is a palindrome" if text == text[::-1] else "is not a palindrome")
