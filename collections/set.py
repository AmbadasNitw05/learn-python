# No duplicates or Uniqueness
# No index - will give error for print(f"item at index: {set[2]}")
# Unordered
# Fast lookups
set={3,4,"Ambadas",3}
print(f"set: {set}")

# Add single element
set.add("Kota")
print(f"set after adding single element using add: {set}")

# Add multiple elements using update method. It will accept list, set, tuple, any iterable
set.update([3,6])
print(f"set after adding multiple elements using update: {set}")

