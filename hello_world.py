import math

print("Hello Python...")

def calculate_total(nums: list[int]) -> int:
    return sum(nums)

print(f"Total of 1,2,3: {calculate_total([1,2,3])}")

def calculate_product(nums: list[int]) -> int:
    return math.prod(nums)

print(f"Product of 1,2,3,4: {calculate_product([1,2,3,4])}")