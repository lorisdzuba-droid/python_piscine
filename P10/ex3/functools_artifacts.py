import functools
import operator
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:
    op: Callable[[int, int], int]
    if operation.lower() == 'max':
        op = max
    elif operation.lower() == 'min':
        op = min
    elif operation.lower() == "multiply":
        op = operator.mul
    else:
        op = operator.add
    return functools.reduce(op, spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire = functools.partial(base_enchantment, power=50, element="fire")
    ice = functools.partial(base_enchantment, power=50, element="ice")
    lightning = functools.partial(base_enchantment, power=50,
                                  element="ligthning")
    return {'fire_enchant': fire,
            'ice_enchant': ice,
            'lightning_enchant': lightning}


@functools.lru_cache(maxsize=128)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n-1) + memoized_fibonacci(n-2)


def spell_dispatcher() -> Callable:

    @functools.singledispatch
    def dispatch_spell(arg: Any) -> list | str:
        return f"Cannot cast spell from {type(arg).__name__}"

    @dispatch_spell.register(int)
    def _(damage: int) -> str:
        return (f"You inflict {damage} damage to your target")

    @dispatch_spell.register(str)
    def _(element: str) -> str:
        return (f"You cast a {element} spell")

    @dispatch_spell.register(list)
    def _(spells: list) -> str:
        results = [str(dispatch_spell(spell)) for spell in spells]
        return (" | ".join(results))
    return dispatch_spell


def main():
    print(50*"=")
    print("Testing Functool artefacts")
    print(50*"=")

    list_int = [1, 2, 3, 15]
    print(f"\n1 - spell_reducer on {list_int}")
    print(50*"-")
    print(f"Max: {spell_reducer(list_int, 'max')}")
    print(f"Min: {spell_reducer(list_int, 'min')}")
    print(f"Multiply: {spell_reducer(list_int, 'multiply')}")
    print(f"Add: {spell_reducer(list_int, 'add')}")
    print(f"Default to Add: {spell_reducer(list_int, 'sub')}")

    print("\n2 - partial_enchanter (fire, ice, lightning) at power 50")
    print(50*"-")

    def base_enchantment(power: int, element: str, target: str) -> str:
        return (f"Cast {element} of power {power} on {target}")
    partial_spell = partial_enchanter(base_enchantment)
    print(partial_spell['fire_enchant'](target='back door'))
    print(partial_spell['ice_enchant'](target='side door'))
    print(partial_spell['lightning_enchant'](target='front door'))

    print("\n3 - memoized_fibonacci")
    print(50*"-")
    try:
        print(memoized_fibonacci(150))
    except Exception as e:
        print(e)

    print("\n4 - spell_dispatcher")
    print(50*"-")
    dispatcher = spell_dispatcher()
    print(f"Int is a damage spell: {dispatcher(7140)}")
    print(f"Str is a enchantment: {dispatcher('Light')}")
    print(f'List is a multicast: {dispatcher(["Fire", 120, "Mud"])}')
    print(f"Other type are not handle: {dispatcher(10.02)}")


if __name__ == "__main__":
    main()
