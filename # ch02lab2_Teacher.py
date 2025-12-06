# ch02lab2_Teacher.py

class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __str__(self):
        return f"{self.name} ({self.gender}, {self.age}세)"

class Teacher(Person):
    def __init__(self, name, age, gender, cl,ex):
        super().__init__(name, age, gender)
        self.ex = ex
        self.cl = cl
    def __str__(self):
        return f"{self.name} ({self.gender}, {self.age}세), {self.cl},{self.ex}"

t1 = Teacher("박민재", 45, "남", "Python", 15)
t2 = Teacher("최은지", 39, "여", "디자인", 10)

print(t1)
print(t2)
