from typing import Callable


def mage_counter() -> Callable:
    count: int = 0

    def counting() -> int:
        nonlocal count
        count += 1
        return count
    return counting


def spell_accumulator(initial_power: int) -> Callable:
    power = 0

    def accumulator() -> int:
        nonlocal power
        power += initial_power
        return power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchantment(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchantment


def memory_vault() -> dict[str, Callable]:
    vault = {}

    def store(key: str, value: str) -> None:
        nonlocal vault
        vault[key] = value

    def recall(key: str) -> str:
        nonlocal vault
        keys = vault.keys()
        if key in keys:
            return vault[key]
        else:
            return "Memory not found"
    return {'store': store, 'recall': recall}


def main():
    print(f"""\n{50*"="}
          Testing Scope of memory
{50*"="}\n""")

    print("\n1 - Testing two counts")
    print(60*"-")
    count = mage_counter()
    count2 = mage_counter()
    for x in range(0, 8):
        print(count(), end=" ")
    print()
    for x in range(0, 8):
        print(count2(), end=" ")

    print("\n\n2 - Testing two power accumulators (10 and 100)")
    print(60*"-")
    power = spell_accumulator(10)
    for x in range(0, 8):
        print(power(), end=" ")
    power = spell_accumulator(100)
    print()
    for x in range(0, 8):
        print(power(), end=" ")

    print("\n\n3 - Testing two enchantments (Fire and Glow)")
    print(60*"-")
    fire_enchantment = enchantment_factory("Fire")
    print(fire_enchantment("Sword"))
    print(fire_enchantment("Ring"))
    glow_enchantment = enchantment_factory("Glow")
    print(glow_enchantment("Rode"))
    print(fire_enchantment("Lasso"))

    print("\n4 - Testing a vault of memory")
    vault = memory_vault()
    try:
        vault['store']('happy', 'I was happy once')
        print(60*"-")
        print(vault['recall']('happy'))
        print(vault["recall"]('sad'))
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
