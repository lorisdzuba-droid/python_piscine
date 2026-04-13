# noqa
# !/usr/bin/env python3

class GardenError(Exception):
    """Generique GardenError that can catch all \
        the differents daughter error."""

    pass


class PlantError(GardenError):
    """Error class that give a message if a plant is wilting."""

    def __init__(self: any, name: str, problem: str) -> None:
        """Initialise.

        Args:
            name (str): name
            problem (str): problem that need to be reported
        """
        self.name = name + ("2")
        self.problem = problem
        super().__init__(f"Caught PlantError: The {name} plant is wilting")


class WaterError(GardenError):
    """Error class that give e message if a reserve of water is empty."""

    def __init__(self: any, name: str, problem: str) -> None:
        """Initialise.

        Args:
            name (str): name
            problem (str): water problem
        """
        self.name = name
        self.problem = problem
        super().__init__(f"Caught WaterError: Not enought water in the {name}")


def monitor_garden() -> None:
    """Fonction that test the custom error message and \
    the more general garden error."""
    plants_reserve = [("tomato", "wiltering"),
                      ("rose", "healthy"),
                      ("tank", "full"),
                      ("watering can", "empty")]
    print("=== Custom Garden Errors Demo ===")
    print("\nTesting PlantError...")
    for name, status in plants_reserve:
        try:
            if status == "wiltering":
                raise PlantError(name, status)
        except PlantError as e:
            print(f"{e}")
    print("\nTesting WaterError...")
    for name, status in plants_reserve:
        try:
            if status == "empty":
                raise WaterError(name, status)
        except WaterError as e:
            print(f"{e}")
    print("\nTesting catching all garden errors...")
    for name, status in plants_reserve:
        try:
            if status == "wiltering":
                raise PlantError(name, status)
            if status == "empty":
                raise WaterError(name, status)
        except GardenError as e:
            print(f"{e}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    monitor_garden()
