"""
Unit Converter
Convert km to miles, kg to pounds, C to F (menu).
Example: Input: 1, 10 -> 10 km = 6.21 miles
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

print("1. Kilometres to miles")
print("2. Kilograms to pounds")
print("3. Celsius to Fahrenheit")
choice = input("Enter choice (1-3): ").strip()
value = float(input("Enter value: "))

if choice == "1":
    print(value, "km =", round(value * 0.621371, 2), "miles")
elif choice == "2":
    print(value, "kg =", round(value * 2.20462, 2), "pounds")
elif choice == "3":
    print(value, "C =", value * 9 / 5 + 32, "F")
else:
    print("Invalid choice")
