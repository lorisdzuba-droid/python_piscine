# noqa
def absolute_imp() -> None:
    """Import from basic."""
    from alchemy.transmutation.basic import lead_to_gold, stone_to_gem
    print(f"lead_to_gold(): {lead_to_gold()}")
    print(f"stone_to_gem(): {stone_to_gem()}")


def relative_imp() -> None:
    """Import from advanced."""
    from alchemy.transmutation.advanced import\
        philosophers_stone, elixir_of_life
    print(f"philosophers_stone(): {philosophers_stone()}")
    print(f"{elixir_of_life.__name__}(): {elixir_of_life()}")


def package_imp() -> None:
    """Import from transmutation __init__.py."""
    import alchemy.transmutation
    print(f"alchemy.transmutation.lead_to_gold(): "
          f"{alchemy.transmutation.lead_to_gold()}")
    print(f"alchemy.transmutation.philosophers_stone(): "
          f"{alchemy.transmutation.philosophers_stone()}")


if __name__ == "__main__":
    print("=== Pathway Debate Mastery ===\n")
    print("Testing Absolute Imports (from basic.py):")
    absolute_imp()

    print("\nTesting Relative Imports (from advanced.py):")
    relative_imp()

    print("\nTesting Package Access:")
    package_imp()
    print("\nBoth pathways work! Absolute: clear, Relative: concise")
