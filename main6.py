students = {
    "Toxir": {"Python", "C++", "English"},
    "Sobir": {"Python", "Java"},
    "Bakir": {"C++", "English", "Python"},
    "Jalil": {"Java", "English"}
}

for key, value in students.items():
    s = 0
    for grade in value:
        s += 1
    print(key, s)

print("\n")
new_students = set()
for val in students.values():
   new_students = new_students.union(val)
print(new_students)

print("\n")

se = set(students["Toxir"]).intersection(students["Bakir"])

print("Toxir va bakirning organayotgan fanlari:\n", se)

print("\n")

sv = students["Sobir"]

print("Sobirning organayotgan fanlari:\n", sv)
