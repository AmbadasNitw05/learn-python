# ordered
# duplicates are allowed
# mutable
# indexed
list=[66, 1,"Ambadas",4.56,True]
print(f"list: {list}")
print(f"item at index 2: {list[2]}")

# Add single element
list.append("Kota")
print(f"list after adding single element using append: {list}")

# Add multiple elements
list.extend([False, 3.3, "Ambadas"])
print(f"list after adding multiple elements using extend: {list}")

# Extend by string will add all chars
list.extend("abc")
print(f"list after extending by a string: {list}")