"""
Factorial
Compute n! with a for loop.
Example: Input: 5 -> Factorial = 120
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

n = int(input("Enter a number: "))
fact = 1
for i in range(2, n + 1):
    fact *= i
print("Factorial =", fact)
