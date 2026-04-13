from ex0.Card import Card


class CreatureCard(Card):
    def __init__(self, name: str,
                 cost: int,
                 rarity: str,
                 attack: int,
                 health: int):

        if attack >= 0 and health > 0:
            self.attack = attack
            self.health = health
            super().__init__(name, cost, rarity)
        else:
            raise ValueError(f"attack {attack} and/or health"
                             f" {health} are not valide.")

    def play(self, game_state: dict) -> dict:
        return ({'card_played': self.name,
                 'mana used': self.cost,
                 'effect': "Creature summoned to battlefield"})

    def attack_target(self, target) -> dict:
        combat = target.health - self.attack
        result = {'attacker': self.name,
                  'target': target.name,
                  'damage dealt': self.attack,
                  'combat_resolved': True if combat <= 0 else False}
        return result
