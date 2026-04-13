from typing import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined_spell(*ar, **kw) -> tuple:
        return (spell1(*ar, **kw), spell2(*ar, **kw))
    return combined_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def multiplied_spell(*ar, **kw) -> int:
        return base_spell(*ar, **kw) * multiplier
    return multiplied_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def valid_spells(*ar, **kw) -> str:
        if condition(*ar, **kw):
            return spell(*ar, **kw)
        else:
            return "Spell fizzled"
    return valid_spells


def spell_sequence(spells: list[Callable]) -> Callable:
    def loop_spell(*ar, **kw) -> list:
        all_spell = []
        for spell in spells:
            all_spell.append(spell(*ar, **kw))
        return all_spell
    return loop_spell


def main():
    # Test spells
    def fireball(target: str, power=10, element="fire") -> str:
        return f"{target} takes {power} {element} damage"

    def heal(target: str, power=10, element="fire") -> str:
        return f"Heal restores {target} for {power} health"

    def damage_spell(target: str, multiplier: int) -> str:
        return f"{target} takes {5 * multiplier} damage"

    def shield_spell(target: str, multiplier: int) -> str:
        return f"{target} gains {3 * multiplier} armor"

    def int_spell(damage: int) -> int:
        return damage

    def conditional(target: str, power=10, element="water") -> bool:
        if element == "water":
            return False
        else:
            return True

    combined = spell_combiner(fireball, heal)
    print("Test spell_combiner - Basic combination:")
    result1 = combined("goblin", power=5, element="plasma")
    print(f"Result: {result1}")
    print()

    print("Test spell_combiner - Multiple arguments:")
    combined2 = spell_combiner(damage_spell, shield_spell)
    result2 = combined2("dragon", 3)
    print(f"Result: {result2}")
    print()

    print("Test multiplier - multiplie by 3")
    mult = power_amplifier(int_spell, 3)
    print("Original: 10")
    res = mult(10)
    print(f"Result: {res}")
    print()

    print("Test Comditional - no water spell")
    cond = conditional_caster(conditional, fireball)
    good_res = cond("goblin", element="fire")
    print(f"Result: {good_res}")
    bad_res = cond("goblin")
    print(f"Water spell result: {bad_res}")
    print()

    print("Test spell_sequence - list of combined and conditional")
    all_spell = [combined, cond]
    seq = spell_sequence(all_spell)
    res = seq("goblin")
    print(f"Result: {res}")


if __name__ == "__main__":
    main()
