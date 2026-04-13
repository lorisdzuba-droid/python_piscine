from .spellbook import record_spell


def validate_ingredients(ingredients: str) -> str:

    ingr_list = ["fire", "air", "earth", "water"]
    for i in ingredients.split():
        if i not in ingr_list:
            return f"{ingredients} - INVALID"
    return f"{ingredients} - VALID"


__all__ = ["record_spell"]
