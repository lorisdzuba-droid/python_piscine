#!/usr/bin/env python3
class Plant:
    def __init__(self, name, height, ages):
        self.name = name
        self.height = height
        self.ages = ages

    def grow(self):
        self.height *= 1.001

    def age(self):
        self.ages += 1

    def get_info(self):
        return f"{self.name}: {self.height:.2f}cm tall, {self.ages} days old"


def ft_plant_growth():
    rose = Plant("Rose", 25, 365)
    oak = Plant("Oak", 3000, 54750)
    pin = Plant("Pin", 2500, 25550)
    plants = [rose, oak, pin]

    for day in range(0, 8):
        print(f"=== Day {day} ===")
        for plant in plants:
            print(f"{Plant.get_info(plant)}")
        for plant in plants:
            plant.grow()
            plant.age()


if __name__ == "__main__":
    ft_plant_growth()
