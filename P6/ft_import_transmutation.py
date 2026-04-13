# noqa
def methode_1() -> None:
    """Methode 1."""
    import alchemy.elements
    print(f"alchemy.elements.create_fire(): {alchemy.elements.create_fire()}")


def methode_2() -> None:
    """Methode 2."""
    from alchemy import create_water
    print(f"create_water(): {create_water()}")


def methode_3() -> None:
    """Methode 3."""
    from alchemy.potions import healing_potion as heal
    print(f"heal(): {heal()}")


def methode_4() -> None:
    """Methode 4."""
    from alchemy import create_water, create_fire, strength_potion
    print(f"create_water(): {create_water()}")
    print(f"create_fire(): {create_fire()}")
    print(f"strength_potion(): {strength_potion()}")


if __name__ == "__main__":
    print("=== Import Transmutation Mastery ===\n")

    print("Method 1 - Full module import:")
    methode_1()
    print("\nMethod 2 - Specific function import:")
    methode_2()
    print("\nMethod 3 - Aliased import:")
    methode_3()
    print("\nMethod 4 - Multiple imports:")
    methode_4()
    print("\nAll import transmutation methods mastered!")
