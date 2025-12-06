# ch01ex1_point.py

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'{self.x, self.y}'
        
p1 = Point(1, 2)
p2 = Point(3, 4)

print(f'p1: {p1}')
print(f'p2: {p2}')
