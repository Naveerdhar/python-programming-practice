"""
Sum of First N Numbers
Loop accumulation.
Example: Input: 100 -> Sum = 5050
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

n = int(input("Enter n: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum =", total)
