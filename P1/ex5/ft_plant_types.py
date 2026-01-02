#!/usr/bin/env python3
class Plant:
    def __init__(self, name, height, age):
        self._name = name
        self._height = height
        self._age = age


class Flower(Plant):

    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self._color = color

    def bloom(self):
        if (self._age % 30) == 0:
            print(f"{self._name} is in full bloom\n")
        else:
            print(f"{self._name} is not ready to bloom\n")

    def get_info(self):
        return (f"{self._name} (Flower): {self._height}cm "
                f"{self._age} days, {self._color} color")


class Tree(Plant):
    def __init__(self, name, height, age, diameter):
        super().__init__(name, height, age)
        self._diameter = diameter

    def produce_shade(self):
        print(f"{self._name} provides "
              f"{2.5 * (self._diameter/100) * (self._height/100):.0f}"
              f" square m of shade\n")

    def get_info(self):
        return (f"{self._name} (Tree): {self._height}cm "
                f"{self._age} days, {self._diameter} diameter")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest, nutri):
        super().__init__(name, height, age)
        self._harvest = harvest
        self._nutri = nutri

    def get_info(self):
        return (f"{self._name} (Vegetable): {self._height}cm "
                f"{self._age} days, {self._harvest} harvest\n"
                f"{self._name} have {self._nutri} calories\n")


def create_plant(*args):
    if len(args) == 4:
        name, height, age, fourth = args
        if isinstance(fourth, str):
            return Flower(name, height, age, fourth)
        elif isinstance(fourth, int):
            return Tree(name, height, age, fourth)
        else:
            raise ValueError(f"Invalide fourth argument type: {fourth}")
    elif len(args) == 5:
        name, height, age, harvest, nutri = args
        if isinstance(harvest, str) and isinstance(nutri, int):
            return Vegetable(name, height, age, harvest, nutri)
        else:
            raise ValueError(f"Invalide fourth or fith "
                             f"arguments type: {harvest} {nutri}")
    else:
        raise ValueError(f"Invalide number of arguments: {len(args)}")


def ft_plant_types():
    tup = [("Rose", 65, 360, "red"), ("Tulipe", 15, 84, "white"),
           ("Oak", 30000, 45050, 95), ("Pin", 2500, 27500, 71),
           ("Sprout", 12, 150, "spring", 800),
           ("Tomato", 180, 269, "automn", 8050)]
    plants = []
    for data in tup:
        try:
            plant = create_plant(*data)
            plants.append(plant)
        except Exception as e:
            print(f"Error creating plant from {data}: {e}")

    print("=== Garden Plant Types ===\n")
    for plant in plants:
        if isinstance(plant, Flower):
            print(f"{Flower.get_info(plant)}")
            Flower.bloom(plant)
        if isinstance(plant, Tree):
            print(f"{Tree.get_info(plant)}")
            Tree.produce_shade(plant)
        if isinstance(plant, Vegetable):
            print(f"{Vegetable.get_info(plant)}")


if __name__ == "__main__":
    ft_plant_types()
