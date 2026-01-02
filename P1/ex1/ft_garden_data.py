#!/usr/bin/env python3
class Plant:
    def __init__(self, name, heigth, age):
        self.name = name
        self.heigth = heigth
        self.age = age


def ft_garden_data():
    rose = Plant("Rose", 25, 395)
    oak = Plant("Oak", 3000, 54750)
    pin = Plant("Pin", 2500, 25550)
    print("=== Garden Plant Registry ===")
    print(f"{rose.name}: {rose.heigth}cm, {rose.age} days old")
    print(f"{oak.name}: {oak.heigth}cm, {oak.age} days old")
    print(f"{pin.name}: {pin.heigth}cm, {pin.age} days old")


if __name__ == "__main__":
    ft_garden_data()
