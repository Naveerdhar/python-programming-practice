"""
Leap Year Check
A year is a leap year if it is divisible by 400, or divisible
by 4 but not by 100.
Example: Input: 2024 -> 2024 is a leap year
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

year = int(input("Enter a year: "))

if year <= 0:
    print("Please enter a positive year")
elif year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")
