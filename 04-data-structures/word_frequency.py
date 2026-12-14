"""
Word Frequency Counter
Count word occurrences using a dictionary.
Example: Input: a sentence -> counts per word
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

sentence = input("Enter a sentence: ").lower()
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(word, ":", count)
