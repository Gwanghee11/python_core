# ch01ex4_Car.py

class Car:
    def __init__(self, car, auto, color, speed):
        self.car = car
        self.auto = auto
        self.color = color
        self.speed = speed
    def info(self):
        print(f'{self.car, self.auto, self.color, self.speed}')


car1 = Car("Sonata", "자동", "빨강", 200)
car2 = Car("Avante", "수동", "파랑", 180)

car1.info()
car2.info()
