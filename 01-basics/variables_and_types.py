"""
Variables and Data Types
Show int, float, str and bool variables with their types.
Example: Output lists each value and type
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

name = "Naveerdhar"
graduation_year = 2028
percentage = 88.6
is_student = True

for value in (name, graduation_year, percentage, is_student):
    print(value, "->", type(value).__name__)
