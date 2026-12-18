students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading", "coding"],
    "Bakir": ["swimming", "writing", "coding"],
    "Jalil": ["coding", "football", "reading"]
}

print(set(students["Toxir"]).intersection(students["Sobir"]))
print(set(students["Toxir"]).intersection(students["Bakir"]))
print(set(students["Sobir"]).intersection(students["Jalil"]))