# noqa
class WateringError(Exception):
    """Custom error that give a custom message."""

    def __init__(self: any, name: str) -> None:
        """Initialise.

        Args:
            name (str): name
        """
        self.name = name
        msg = f"Cannot water {name} - invalide plant!"
        super().__init__(msg)


def water_plants(plant_list: list[str]) -> None:
    """Test the plants in the list and water them except if \
    the name is "None" then sends a custom error and always print \
    the message in the finally block."""
    error_occured = False
    try:
        for plant in plant_list:
            if plant == "None":
                raise WateringError(plant)
            else:
                print(f"Watering {plant}")
    except WateringError as e:
        error_occured = True
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")
        if error_occured is False:
            print("Watering completed successfully!\n")


def test_watering_system() -> None:
    """Test the water_plant fonction with \
    a valide plant_list1 and an invalide plant_list2."""
    plant_list1 = [("tomato"),
                   ("rose"),
                   ("lettuce"),
                   ("carrots")]
    plant_list2 = [("tomato"),
                   ("None"),
                   ("lettuce"),
                   ("carrots")]
    print("=== Garden Watering System ===\n")
    print("Testing normal watering...")
    water_plants(plant_list1)
    print("Testing with error...")
    water_plants(plant_list2)
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
