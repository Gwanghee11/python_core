# ch03lab1_Vector.py

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'{self.x}, {self.y}'

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __eq__(self, other):
        return Vector(self.x == other.x, self.y == other.y)

    def __mul__(self, other):
        return Vector(self.x * other.x, self.y * other.y)


v1 = Vector(2, 3)
v2 = Vector(4, 1)

print(v1 + v2)   # Vector(6, 4)
print(v1 - v2)   # Vector(-2, 2)
print(v1 * v2)   # Vector(6, 4)
print(v1 == v2) 
