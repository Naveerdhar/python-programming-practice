"""
Fibonacci Series
Generate first n terms with a function.
Example: Input: 8 -> 0 1 1 2 3 5 8 13
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

def fibonacci(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series


n = int(input("How many terms? "))
print(*fibonacci(n))
