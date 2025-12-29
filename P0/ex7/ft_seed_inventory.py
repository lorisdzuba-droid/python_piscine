def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        word = str(f"{quantity} {unit} available")
        print(f"{seed_type} seeds: {word}")
    elif unit == "grams":
        word = str(f"{quantity} {unit} total")
        print(f"{seed_type} seeds: {word}")
    elif unit == "area":
        word = str(f"covers {quantity} square meters")
        print(f"{seed_type} seeds: {word}")
    else:
        print("Unknown unit type")
