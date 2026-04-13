# noqa

class Plant():
    """Plant class."""

    def __init__(self: any, name: str, water: int, sun: int) -> None:
        """Initialise.

        Args:
            name (str): name
            water (int): amount of water
            sun (int): amount of sun
        """
        self.name = name
        self.water = water
        self.sun = sun


class GardenError(Exception):
    """Generique GardenError that can catch all \
        the differents daughter error."""

    pass


class PlantError(GardenError):
    """Error class that give a message if a plant is wilting."""

    def __init__(self: any) -> None:
        """Initialise with a custom message in the parent class."""
        mes = "Caught PlantError: The Tomato plant is wilting"
        super().__init__(mes)


class WaterError(GardenError):
    """Error class that give a message if a reserve of water is empty."""

    def __init__(self: any) -> None:
        """Initialise with a custom message in the parent class."""
        message = "Caught WaterError: Not enought water in the tank"
        super().__init__(message)


class GardenManager():
    """Manage a collection of plants with watering and health checks.

    This class provides methods to add plants, water them, check their
    health status, and test error handling for garden-related exceptions.
    """

    _plants = []

    @classmethod
    def add_plant(cls: any, plant: Plant) -> None:
        """Add a plant to the garden manager's collection.

        Args:
            plant: The plant object to add.

        Raises:
            Exception: If the plant name is empty.
        """
        try:
            if not plant.name:
                raise Exception("Error adding plant: "
                                "Plant name cannot be empty!")
            cls._plants.append(plant)
            print(f"Added {plant.name} successfully")
        except Exception as e:
            print(f"{e}")

    @classmethod
    def water_plant(cls: any) -> None:
        """Water all plants in the collection.

        Raises:
            WaterError: If any watering-related error occurs.
        """
        try:
            for plant in cls._plants:
                print(f"Watering {plant.name}")
        except WaterError as e:
            print(f"{e}")
        finally:
            print("Closing watering system (cleanup)")

    @classmethod
    def checking_plant(cls: any) -> None:
        """Check health status of all plants.

        Verify each plant's name, water level, and sunlight hours.

        Raises:
            ValueError: If plant name is empty.
            ValueError: If water level is below minimum (1).
            ValueError: If water level exceeds maximum (10).
            ValueError: If sunlight hours are below minimum (2).
            ValueError: If sunlight hours exceed maximum (12).
        """
        try:
            for plant in cls._plants:
                if not plant.name:
                    raise ValueError("Error: Plant name cannot be empty!")
                if 1 > plant.water:
                    raise ValueError(f"Error: Water level "
                                     f"{plant.water} is too low (min 1)")
                if 10 < plant.water:
                    raise ValueError(f"Error: Water level "
                                     f"{plant.water} is too high (max 10)")
                if 2 > plant.sun:
                    raise ValueError(f"Error: Sunlight hours "
                                     f"{plant.sun} is too low (min 2)")
                if 12 < plant.sun:
                    raise ValueError(f"Error: Sunlight hours "
                                     f"{plant.sun} is too high (max 12)")
                print(f"{plant.name}: is healthy "
                      f"(water: {plant.water}, sun: {plant.sun})")
        except ValueError as e:
            print(f"{e}")

    @staticmethod
    def test_error() -> None:
        """Test garden error handling system.

        Raises and catches various garden-related exceptions to verify
        error handling functionality.

        Raises:
            WaterError: Test water-related exception handling.
            PlantError: Test plant-related exception handling.
        """
        for i in range(1, 3):
            try:
                if i == 1:
                    raise WaterError
                if i == 2:
                    raise PlantError
            except GardenError as e:
                print(f"{e}")
            finally:
                print("System recovered and continuing...\n")


def main() -> None:
    """Fonction that test the Error classes."""
    Tomato = Plant("tomato", 2, 10)
    Lettuce = Plant("lettuce", 6, -9)
    Empty = Plant("", 6, 6)
    print("=== Garden Management System ===\n")
    print("Adding plants to garden...")
    GardenManager.add_plant(Tomato)
    GardenManager.add_plant(Lettuce)
    GardenManager.add_plant(Empty)
    print("\nWatering plants...")
    GardenManager.water_plant()
    print("\nChecking plant health...")
    GardenManager.checking_plant()
    print("\nTesting error recovery...")
    GardenManager.test_error()
    print("Garden management system test complete!")


if __name__ == "__main__":
    main()
