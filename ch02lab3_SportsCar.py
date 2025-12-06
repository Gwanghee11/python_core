# ch02lab3_SportsCar.py

class Car:
    def __init__(self, model, gear, color, max_speed):
        self.model = model
        self.gear = gear
        self.color = color
        self.max_speed = max_speed

    def info(self):
        print(f"{self.color}색 {self.model} ({self.gear}) - 최고속도 {self.max_speed}km/h")

class SportsCar(Car):
    def __init__(self, model, gear, color, max_speed, turbo):
        super().__init__(model, gear, color, max_speed)
        self.turbo = turbo

    def info(self):
        turbo_state = "적용" if self.turbo else "미적용"
        print(f"{self.color}색 {self.model} ({self.gear}) - 최고속도 {self.max_speed}km/h 터보:{turbo_state}")

s1 = SportsCar("Supra", "수동", "빨강", 250, True)
s2 = SportsCar("Mustang", "자동", "검정", 240, False)

s1.info()
s2.info()
