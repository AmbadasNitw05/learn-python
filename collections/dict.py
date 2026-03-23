# dict is like HashMap in java but in more powerful way
person = {
    "name": "Ambadas",
    "age": 41
}

print(f"Name using key: {person["name"]}")
print(f"Age using get: {person.get("age")}")

# adding new key value pair
person["city"] = "Hyderabad"

for key, value in person.items():
    print(f"key: {key}, value: {value}")

# Removing by key
person.pop("city")
print("Keys after removing city using pop: ")
for key in person:
    print(key)

print("values: ")
for value in person.values():
    print(value)


# Key must be immutable
sample = {
    1: "abc",
    "str_key": 100,
    (1,3): "tuple"
}

print(f"sample dict: {sample}")