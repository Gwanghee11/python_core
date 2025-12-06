# ch02ex4_ElectricCar.py

class car:
    def __init__(self, name, auto, color, speed):
        self.name = name
        self.auto = auto
        self.color = color
        self.speed = speed

    def info(self):
        print(f'{self.name}: {self.auto}, {self.color}, {self.speed}')

class ElectricCar(car):
    def __init__(self, name, auto, color, speed, battery):
        super().__init__(name, auto, color, speed)
        self.battery = battery

    def info(self):
        print(f'{self.name}: {self.auto}, {self.color}, {self.speed}, {self.battery}')


car1 = ElectricCar("IONIQ5", "자동", "화이트", 185, 77)
car2 = ElectricCar("EV6", "자동", "블루", 190, 80)

car1.info()
car2.info()
