students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading"],
    "Bakir": ["swimming", "writing"],
    "Jalil": ["coding", "football", "reading"]
}

new_students = {}
for key, value in students.items():
    s = 0
    for hobby in value:
        s += 1
        new_students[key] = s
print(new_students)