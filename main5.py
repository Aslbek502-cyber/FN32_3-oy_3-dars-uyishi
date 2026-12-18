students = {
    "Toxir": ["991234567", "951112233"],
    "Sobir": ["991234567", "901234567"],
    "Bakir": ["951112233", "931112233"]
}

new_students = set()

for value in students.values():
    new_students = new_students.symmetric_difference(value)
print(new_students)