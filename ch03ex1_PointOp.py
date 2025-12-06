# ch03ex1_PointOp.py
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x}, {self.y})'

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y



p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2
p4 = p1 - p2
print(f'p1: {p1}, p2: {p2}')
print(f'p1 + p2: {p3}')
print(f'p1 - p2: {p4}')
print(f'p1 == p2: {p1 == p2}')
