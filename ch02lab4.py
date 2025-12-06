# ch02lab4.py

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'Point({self.x}, {self.y})'

    def add(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Point(x, y)

    def sub(self, other):
        x = self.x - other.x
        y = self.y - other.y
        return Point(x, y)

p1 = Point(1, 2)
p2 = Point(3, 4)

p3 = p1.add(p2)
print(p3)
p4 = p1.sub(p2)
print(p4)
#p4 = p1.sub(p2)
