from ex4.TournamentCard import TournamentCard


class TournamentPlatform ():
    registre = {}
    number = 000
    match = 0

    def register_card(self, card: TournamentCard) -> str:
        key = f'{card.name}_{self.number}'
        self.registre[key] = card
        self.number += 1
        card.id = key
        parent_name = [cls.__name__ for cls in type(card).__mro__[1:]]
        return f"""{card.name} (ID: {key}):
        - Interfaces: {parent_name[:-2]}
        - Rating: {card.rating}
        - Record: {card.win}-{card.lose}"""

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        player1 = TournamentCard("voidling", 0, "NC", 0, 1)
        player2 = TournamentCard("voidling", 0, "NC", 0, 1)
        for id, card in self.registre.items():
            if id == card1_id:
                player1 = card
            if id == card2_id:
                player2 = card
        if (player1.attacks > player2.defence
           and player1.defence > player2.attacks):
            player1.update_wins(1)
            player2.update_losses(1)
            self.match += 1
            self.update_cards()
            return {'winner': player1.name, 'loser': player2.name,
                    'winner_rating': {player1.calculate_rating()},
                    'loser_rating': {player2.calculate_rating()}}
        if (player2.attacks > player1.defence
           and player2.defence > player1.attacks):
            player2.update_wins(1)
            player1.update_losses(1)
            self.match += 1
            self.update_cards()
            return {'winner': player2.name, 'loser': player1.name,
                    'winner_rating': {player2.calculate_rating()},
                    'loser_rating': {player1.calculate_rating()}}
        else:
            self.update_cards()
            self.match += 1
            return {'Draw': f"The creatures {player1.name} and {player2.name} "
                    f"killed one another"}

    def get_leaderboard(self) -> list:
        leaderboard = []
        for card in self.registre.values():
            leaderboard.append(card)
        leaderboard.sort(key=lambda x: x.rating, reverse=True)
        return (leaderboard)

    def generate_tournament_report(self) -> dict:
        total_rating = sum(rat.rating for rat in self.registre.values())
        return {'Total_card': len(self.registre), 'matches_played': self.match,
                'avg_rating': total_rating/len(self.registre)}

    def update_cards(self) -> None:
        board = self.get_leaderboard()
        for card in self.registre.values():
            card.leaderboard = board
