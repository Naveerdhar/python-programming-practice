"""
Dictionary: Student Record
Store and print a student record with a dictionary.
Example: Output prints each key and value
Author: Naveerdhar Karri (Python programming practice, beginner level)
"""

student = {
    "name": "Naveerdhar Karri",
    "course": "B.Tech EEE (pursuing)",
    "college": "Pragati University",
}

for key, value in student.items():
    print(key, ":", value)
