# noqa: D100
# !/usr/bin/env python3

class Plant:
    """Base class representing a generic plant."""

    def __init__(self, name, height, age):
        """Initialize a Plant instance.

        Args:
            name (str): The name of the plant.
            height (int): The height of the plant in centimeters.
            age (int): The age of the plant in days.
        """
        self._name = name
        self._height = height
        self._age = age


class Flower(Plant):
    """A flowering plant with color attribute."""

    def __init__(self, name, height, age, color):
        """Initialize a Flower instance.

        Args:
            name (str): The name of the flower.
            height (int): The height of the flower in centimeters.
            age (int): The age of the flower in days.
            color (str): The color of the flower.
        """
        super().__init__(name, height, age)
        self._color = color

    def bloom(self):
        """Check and display if the flower is in bloom.

        A flower blooms every 30 days based on its age.
        """
        if (self._age % 30) == 0:
            print(f"{self._name} is in full bloom\n")
        else:
            print(f"{self._name} is not ready to bloom\n")

    def get_info(self):
        """Return formatted information about the flower.

        Returns:
            str: Formatted string with flower details.
        """
        return (f"{self._name} (Flower): {self._height}cm "
                f"{self._age} days, {self._color} color")


class Tree(Plant):
    """A tree plant with trunk diameter attribute."""

    def __init__(self, name, height, age, diameter):
        """Initialize a Tree instance.

        Args:
            name (str): The name of the tree.
            height (int): The height of the tree in centimeters.
            age (int): The age of the tree in days.
            diameter (int): The trunk diameter of the tree.
        """
        super().__init__(name, height, age)
        self._diameter = diameter

    def produce_shade(self):
        """Calculate and display the shade area produced by the tree.

        Shade area is calculated based on diameter and height.
        """
        print(f"{self._name} provides "
              f"{2.5 * (self._diameter/100) * (self._height/100):.0f}"
              f" square m of shade\n")

    def get_info(self):
        """Return formatted information about the tree.

        Returns:
            str: Formatted string with tree details.
        """
        return (f"{self._name} (Tree): {self._height}cm "
                f"{self._age} days, {self._diameter} diameter")


class Vegetable(Plant):
    """A vegetable plant with harvest season and nutritional info."""

    def __init__(self, name, height, age, harvest, nutri):
        """Initialize a Vegetable instance.

        Args:
            name (str): The name of the vegetable.
            height (int): The height of the vegetable in centimeters.
            age (int): The age of the vegetable in days.
            harvest (str): The harvest season of the vegetable.
            nutri (int): The caloric content of the vegetable.
        """
        super().__init__(name, height, age)
        self._harvest = harvest
        self._nutri = nutri

    def get_info(self):
        """Return formatted information about the vegetable.

        Returns:
            str: Formatted string with vegetable details.
        """
        return (f"{self._name} (Vegetable): {self._height}cm "
                f"{self._age} days, {self._harvest} harvest\n"
                f"{self._name} have {self._nutri} calories\n")


def create_plant(*args):
    """Create appropriate plant instances.

    Determines plant type based on number and type of arguments.

    Args:
        *args: Variable length arguments for plant creation.
            - 4 args: (name, height, age, color) for Flower
            - 4 args: (name, height, age, diameter) for Tree
            - 5 args: (name, height, age, harvest, nutri) for Vegetable

    Returns:
        Plant: An instance of Flower, Tree, or Vegetable.

    Raises:
        ValueError: If arguments don't match any valid plant type.
    """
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
    """Demonstration function for plant types.

    Create various plant instances and display their information.
    """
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
