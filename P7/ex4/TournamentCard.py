from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard (Card, Combatable, Rankable):
    leaderboard = []

    def __init__(self, name: str,
                 cost: int,
                 rarity: str, attacks: int, defence: int):
        super().__init__(name, cost, rarity)
        self.win = 0
        self.lose = 0
        self.rating = 100
        self.attacks = attacks
        self.defence = defence
        self.id = ""

    def play(self, game_state: dict) -> dict:
        result = {'card_played': self.name,
                  'mana used': self.cost,
                  'effect': game_state['effect']}
        return result

    def attack(self, target) -> dict:
        return {'attacker': self.name, 'target': target['name'],
                'damage': self.attacks}

    def calculate_rating(self) -> int:
        self.rating = 100 - self.lose * 10 + self.win * 12
        return self.rating

    def get_tournament_stats(self) -> dict:
        return {'win': self.win, 'lose': self.lose, 'rating': self.rating}

    def update_wins(self, wins: int) -> None:
        self.win += wins

    def update_losses(self, losses: int) -> None:
        self.lose += losses

    def get_rank_info(self) -> dict:
        try:
            position = 0
            for card in self.leaderboard:
                position += 1
                if card is self:
                    return {f'{self.name}': f"rank {position}"}
            return {f'{self.name}': "Unrank"}
        except Exception as e:
            return {'Error': e}

    def defend(self, incoming_damage: int) -> dict:
        life = self.defence - incoming_damage

        return {'defender': self.name, 'damage_taken': incoming_damage,
                'damage_blocked': self.defence,
                'still_alive': [True if life >= 0 else False]}
