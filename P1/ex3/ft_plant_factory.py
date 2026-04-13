# noqa: D100
# !/usr/bin/env python3
class Plant:
    """Store plant infos and a get methode."""

    def __init__(self, name, height, age):
        """Intialise.

        Args:
            name (str): name
            height (int): height in cm
            age (int): age in days
        """
        self.name = name
        self.height = height
        self.age = age

    def get_info(self):
        """Get methode.

        Returns:
            str: string with instance infos
        """
        return f"{self.name} ({self.height}cm tall, {self.age} days)"


def ft_plant_factory():
    """Initialise multiple plants in one fonction."""
    tup = [("Rose", 25, 365),
           ("Oak", 3000, 54750),
           ("Pin", 2500, 25550),
           ("Larch", 2600, 26525),
           ("Maple", 2400, 48500)]
    list_plant = []

    print("=== Plant Factory Output ===\n")

    for name, height, age in tup:
        plant = Plant(name, height, age)
        list_plant.append(plant)
        print(f"Created: {plant.get_info()}")

    print(f"\nTotal plants created: {len(list_plant)}")


if __name__ == "__main__":
    ft_plant_factory()
