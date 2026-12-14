"""
Simple Calculator
Add/subtract/multiply/divide two numbers.
Example: Input: 20, 4, / -> Result = 5.0
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+ - * /): ").strip()

if op == "+":
    result = a + b
elif op == "-":
    result = a - b
elif op == "*":
    result = a * b
elif op == "/":
    result = a / b if b != 0 else "undefined (division by zero)"
else:
    result = "invalid operator"

print("Result =", result)
