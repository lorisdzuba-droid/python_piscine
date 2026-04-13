from abc import ABC


class Magical(ABC):
    def cast_spell(self, spell_name: str, targets: list) -> dict:
        ...

    def channel_mana(self, amount: int) -> dict:
        ...

    def get_magic_stats(self) -> dict:
        ...
