"""
Multiplication Table
Print table up to 10.
Example: Input: 6 -> 6 x 1 = 6 ...
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
