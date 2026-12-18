products = {
    "olma": 12000,
    "banan": 25000,
    "uzum": 18000,
    "anor": 22000,
    "nok": 15000
}

yangi_nom = input("mahsulot nomini kiriting:").strip().lower()
yangi_narx = int(input("narx kiriting: "))
products[yangi_nom] = yangi_narx

print("\n")
name = set()
price = set()

for key, value in products.items():
    name.add(key)
    price.add(value)
print(name)
print(price)

print("\n")

for ke , val in products.items():
 print(ke)
 print(val)
