class Car:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self.speed = speed

    def accelerate(self, amount):
        self.speed += amount
        print("Current Speed:", self.speed)

    def brake(self, amount):
        self.speed = max(0, self.speed - amount)
        print("Current Speed:", self.speed)


car1 = Car("Toyota")

car1.accelerate(80)
car1.accelerate(30)
car1.brake(30)
car1.brake(20)