def record_spell(spell_name: str, ingredients: str) -> str:
    from .validator import validate_ingredients
    if validate_ingredients(ingredients).split()[-1] == "VALID":
        return (f"Spell recorded: {spell_name} "
                f"({validate_ingredients(ingredients)})")
    else:
        return (f"Spell rejected: {spell_name} "
                f"({validate_ingredients(ingredients)})")
