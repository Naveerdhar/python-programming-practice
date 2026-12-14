"""
Prime Number Check
is_prime() function with trial division.
Example: Input: 29 -> 29 is prime
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


n = int(input("Enter a number: "))
print(n, "is prime" if is_prime(n) else "is not prime")
