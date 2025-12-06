# ch01lab1_Point3D.py

class Point3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __str__(self):
        return f'{self.x}, {self.y}, {self.z}'

p1 = Point3D(1, 2, 3)
p2 = Point3D(4, 5, 6)

print(f'p1: {p1}')
print(f'p2: {p2}')

