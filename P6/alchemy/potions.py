# noqa

def healing_potion() -> str:
    """Heal.

    Returns:
        str: message
    """
    from .elements import create_fire, create_water
    return f"Healing potion brewed with {create_fire()} and {create_water()}"


def strength_potion() -> str:
    """Strength.

    Returns:
        str: message
    """
    from .elements import create_fire, create_earth
    return f"Strength potion brewed with {create_earth()} and {create_fire()}]"


def invisibility_potion() -> str:
    """Invis.

    Returns:
        str: message
    """
    from .elements import create_air, create_water
    return (f"Invisibility potion brewed with "
            f"{create_air()} and {create_water()}")


def wisdom_potion() -> str:
    """Wisdom.

    Returns:
        str: message
    """
    from .elements import create_fire, create_water, create_air, create_earth
    return (f"Wisdom potion brewed with all elements: "
            f"{create_earth(), create_air(), create_fire(), create_water()}")
