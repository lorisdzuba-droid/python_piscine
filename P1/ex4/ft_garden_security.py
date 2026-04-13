# noqa: D100
# !/usr/bin/env python3
class Plant:
    """Store plant info in ecapsulated form and plant methode."""

    def __init__(self, name, height, age):
        """Intialise.

        Args:
            name (str): name
            height (int): height in cm
            age (int): age in days
        """
        self.name = name
        self.__height = height
        self.__age = age

    def get_info(self):
        """Get methode.

        Returns:
            str: string with infos
        """
        return f"{self.name}: {self.__height}cm tall, {self.__age} days old"

    def get_height(self):
        """Get for height.

        Returns:
            str: Height
        """
        return f"{self.__height} cm"

    def get_age(self):
        """Get for age.

        Returns:
            str: age
        """
        return f"{self.__age} days"

    def set_height(self, n_height):
        """Set for Height.

        Args:
            n_height (int): if it's positive chane the height
        """
        if (n_height < 0):
            print(f"invalid height: {n_height} cm [REJECTED] \n")
        else:
            self.__height = n_height
            print(f"{self.name} Height updated {n_height} cm [OK]\n"
                  f"Security: Negative height rejected\n")

    def set_age(self, n_age):
        """Set for age.

        Args:
            n_age (int): if it's positive change age
        """
        if (n_age < 0):
            print(f"invalid age: {n_age} days [REJECTED] \n")
        else:
            self.__age = n_age
            print(f"{self.name} Age updated: {n_age} days [OK]\n"
                  f"Security: Negative age rejected\n")


def ft_garden_security():
    """Initialise Plant class with some private\
       informations and manipulate them."""
    tup = [("Rose", 25, 365), ("Oak", 3000, 54750),
           ("Pin", -2500, 25550),
           ("Larch", 2600, 26525),
           ("Maple", 2400, 48500)]
    list_plant = []
    i = 1

    print("=== Garden Secured Factory ===\n")

    for name, height, age in tup:
        if height > 0 and age > 0:
            plant = Plant(name, height, age)
            list_plant.append(plant)
            print(f"Created: {plant.get_info()}")
        elif height < 0:
            print(f"invalid height: {height} cm [REJECTED]")
        elif age < 0:
            print("invalid age: {age} days [REJECTED]")

    print(f"\nTotal plants created: {len(list_plant)}\n")

    print("=== Garden Security System ===\n")
    list_plant[1].set_height(50)
    list_plant[2].set_height(-8)
    list_plant[0].set_age(-58)
    list_plant[3].set_age(50000000)

    print(f"Safe access to the age and height of {list_plant[i].name} "
          f"{list_plant[i].get_age()},{list_plant[i].get_height()}")

    # print(f"Safe access to the age and height of {list_plant[i].name} "
    #       f"{list_plant[i].__age()},{list_plant[i].__height()}")


if __name__ == "__main__":
    ft_garden_security()
