"""
Largest of Three Numbers
Compare three numbers.
Example: Input: 12 45 30 -> Largest = 45
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

a, b, c = map(int, input("Enter three numbers: ").split())
print("Largest =", max(a, b, c))
