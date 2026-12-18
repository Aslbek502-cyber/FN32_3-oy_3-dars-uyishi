students = {
    "Toxir": {
        "phone": "991234567",
        "city": "Fergana"
    },
    "Sobir": {
        "phone": "901234567",
        "city": "Tashkent"
    },
    "Bakir": {
        "phone": "991234567",
        "city": "Fergana"
    },
    "Jalil": {
        "phone": "931234567",
        "city": "Andijan"
    }
}

se = set()
s = set()
for key, value in students.items():
    print(key, value)
    se.add(value["city"])
    s.add(value["phone"])
print("\n")
print(se)
print("\n")
print(s)