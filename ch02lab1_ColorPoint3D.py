# ch02lab1_ColorPoint3D.py

class Point3d:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __str__(self):
        return f"Point3D({self.x}, {self.y}, {self.z})"

class ColorPoint3D(Point3d):
    def __init__(self, x, y, z, color):
        super().__init__(x, y, z)
        self.color = color
    def __str__(self):
        return f'ColorPoint3D({self.x}, {self.y}, {self.z}, color={self.color})' 

p1 = ColorPoint3D(1, 2, 3, "red")
print(p1)
