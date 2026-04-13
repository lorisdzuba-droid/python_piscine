from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Magical, Combatable):
    def __init__(self, name: str, cost: int,
                 rarity: str, power: int, defence: int, range: str):
        super().__init__(name, cost, rarity)
        self.power = power
        self.defence = defence
        self. range = range
        self.mana = 10

    def play(self, game_state: dict) -> dict:
        return {'name': self.name, 'type': "Elite Card"}

    def attack(self, target) -> dict:
        return {'attacker': self.name, 'target': target['name'],
                'damage': self.power, 'combat_type': self.range}

    def defend(self, incoming_damage: int) -> dict:
        life = self.defence - incoming_damage

        return {'defender': self.name, 'damage_taken': incoming_damage,
                'damage_blocked': self.defence,
                'still_alive': [True if life >= 0 else False]}

    def get_combat_stats(self) -> dict:
        return {'power': {self.power}, 'defence': self.defence}

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        return {'caster': self.name, 'spell': spell_name, 'targets': targets}

    def channel_mana(self, amount: int) -> dict:
        self.mana += amount
        return {'channeled': amount, 'total_mana': self.mana}

    def get_magic_stats(self) -> dict:
        return {'mana': self.mana, 'range': self.range}
