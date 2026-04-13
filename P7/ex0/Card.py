from abc import ABC, abstractmethod


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str):
        self.name = name
        self.cost = cost
        self.rarity = rarity

    def get_card_info(self) -> dict:
        info = {'name': self.name, 'cost': self.cost, 'rarity': self.rarity}
        return info

    def is_playable(self, available_mana: int) -> bool:
        if self.cost <= available_mana:
            return True
        else:
            return False

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        result = {'card_played': self.name,
                  'mana used': self.cost,
                  'effect': game_state['effect']}
        return result
