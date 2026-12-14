"""
Simple Interest Function
SI = P x R x T / 100.
Example: Input: 10000 5 2 -> 1000.0
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

def simple_interest(principal, rate, time):
    return principal * rate * time / 100


p, r, t = map(float, input("Enter principal, rate, time: ").split())
print("Simple Interest =", simple_interest(p, r, t))
