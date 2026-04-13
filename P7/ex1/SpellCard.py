from ex1 import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self.used = 1

    def play(self, game_state: dict) -> dict:
        if self.used > 0:
            self.used -= 1
            return ({'card_played': self.name, 'mana used':
                     self.cost, 'effect': self.effect_type})
        else:
            return ({'Error': f"Spell: {self.name} has already been used"})

    def resolve_effect(self, targets: list) -> dict:
        ...
