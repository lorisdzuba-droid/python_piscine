from typing import Callable, Any
import functools
from datetime import datetime


def spell_timer(func: Callable) -> Callable:
    @functools.wraps(func)
    def time_decorator(*ar: Any, **kw: Any) -> Any:
        print(f"Casting {func.__name__}")
        start = datetime.now()
        result = func(*ar, **kw)
        end = datetime.now()
        print(f"Spell completed in {(end - start).total_seconds():.6f} second")
        return result
    return time_decorator


def power_validator(min_power: int) -> Callable:
    def decorator(func) -> Callable:
        @functools.wraps(func)
        def validate_decorator(*ar: Any, **kw: Any) -> Any:
            for a in ar:
                if isinstance(a, int):
                    if a >= min_power:
                        return func(*ar, **kw)
                    else:
                        return "Insufficient power for this spell"
        return validate_decorator
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func) -> Callable:
        n = 0

        @functools.wraps(func)
        def never_give_up(*ar: Any, **kw: Any) -> Any:
            nonlocal n
            if n < max_attempts:
                try:
                    n += 1
                    result = func(*ar, **kw)
                    return result
                except Exception:
                    print(f"Spell failed, retrying... ({n}/{max_attempts})")
                    never_give_up(*ar, **kw)
            return f"Spell casting failed after {max_attempts} attempts"
        return never_give_up
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) > 2:
            for char in name:
                if not char.isalpha() and char != " ":
                    return False
            return True
        return False

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with power {power}"


@spell_timer
def magic_missils(power: int) -> str:
    return f"Cast {power} magic missils"


@power_validator(150)
def fire_missils(power: int) -> str:
    return f"Cast {power} fire missils"


@spell_timer
@power_validator(10)
@retry_spell(10)
def failed_spell(power: int) -> None:
    raise ValueError


if __name__ == "__main__":
    print(50*"=")
    print("Testing Custom Decorators")
    print(50*"=")
    print("\n1 - Testing Spell Timer")
    print(50*"-")
    print(magic_missils(500))
    print("\n2 - Testing Name Validator")
    print(50*"-")
    print(f"Validating Mage Mike names: "
          f"{MageGuild.validate_mage_name('Mike')}")
    print(f"Validating Mage Mike the 3rd names: "
          f"{MageGuild.validate_mage_name('Mike the 3rd')}")
    print("\n3 - Testing Power Validator")
    print(50*"-")
    print(fire_missils(140))
    mage = MageGuild()
    print(mage.cast_spell("FizzBang", 10))
    print("\n4 - Testing Retry Spell (10 times) with "
          "timer and power validation")
    print(50*"-")
    print(failed_spell(100))
