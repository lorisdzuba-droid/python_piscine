from ex1 import Card


class ArtifactCard(Card):
    def __init__(self, name: str,
                 cost: int,
                 rarity: str,
                 durability: int,
                 effect: str):
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: dict) -> dict:
        return ({'card_played': self.name,
                 'mana used': self.cost,
                 'effect': self.effect})

    def activate_ability(self) -> dict:
        ...
