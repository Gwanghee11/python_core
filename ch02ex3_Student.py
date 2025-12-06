# ch02ex3_Student.py

class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __str__(self):
        return f'{self.name}: {self.age}, {self.gender}'

class Student(Person):
    def __init__(self, name, age, gender, st_id, major):
        super().__init__(name, age, gender)
        self.st_id = st_id
        self.major = major
    def __str__(self):
        return f'{self.name}: {self.age}, {self.gender}, {self.st_id}, {self.major}'

p1 = Student("이도윤", 20, "남", "2025001", "컴퓨터공학")
p2 = Student("김시원", 19, "여", "2025002", "디자인")

print(p1)
print(p2)
