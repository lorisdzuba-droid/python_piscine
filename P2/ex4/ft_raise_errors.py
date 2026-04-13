# noqa

def check_plant_health(plant_name: str,
                       water_level: int, sunlight_hours: int) -> None:
    """Check the values givens and raise a custome error message if an if \
    condition is trigered or print a message if none of them is."""
    try:
        if not plant_name:
            raise ValueError("Error: Plant name cannot be empty!")
        if 1 > water_level:
            raise ValueError(f"Error: Water level "
                             f"{water_level} is too low (min 1)")
        if 10 < water_level:
            raise ValueError(f"Error: Water level "
                             f"{water_level} is too high (max 10)")
        if 2 > sunlight_hours:
            raise ValueError(f"Error: Sunlight hours "
                             f"{sunlight_hours} is too low (min 2)")
        if 12 < sunlight_hours:
            raise ValueError(f"Error: Sunlight hours "
                             f"{sunlight_hours} is too high (max 12)")
        print(f"Plant {plant_name} is healthy!")
    except ValueError as e:
        print(f"{e}")


def test_plant_checks() -> None:
    """Test different combinaison of value for the check_plant_health to \
     triger the different error possible."""
    print("=== Garden Plant Health Checker ===")
    print("\nTesting good values...")
    check_plant_health("tomato", 5, 12)
    print("\nTesting empty plant name...")
    check_plant_health("", 5, 10)
    print("\nTesting bad water level...")
    check_plant_health("to", -5, 10)
    print("\nTesting bad sunlight hours...")
    check_plant_health("to", 5, 100)
    print("\nAll error raising tests completed!")


if __name__ == "__main__":
    test_plant_checks()
