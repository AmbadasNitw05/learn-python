class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hi, I'm {self.name}")

# Create object
p = Person("Ambadas", 41)
p.greet()