# ch01lab1_Person.py

class Person:
    def __init__(self, name, age, gender, birth):
        self.name = name
        self.age = age
        self.gender = gender
        self.birth = birth
        
    def __str__(self):
        return f'{self.name, self.age, self.gender, self.birth}'

p1 = Person("홍길동", 25, "남", "2000-05-01")
p2 = Person("김영희", 22, "여", "2003-08-17")
print(p1)
print(p2)
