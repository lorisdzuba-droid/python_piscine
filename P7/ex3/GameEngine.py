from ex3.GameStrategy import GameStrategy
from ex3.CardFactory import CardFactory


class GameEngine():
    hand1 = []
    board1 = []

    hand2 = []
    board2 = []

    strat = GameStrategy()
    turn = 0
    cards_played = 0
    death = 0

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        deck = factory.create_themed_deck(60)
        self.hand1 = [deck, 12]
        self.board1 = []
        deck = factory.create_themed_deck(60)
        self.hand2 = [deck, 12]
        self.board2 = []
        self.strat = strategy

    def simulate_turn(self) -> dict:
        self.turn += 1
        turn_data = self.strat.execute_turn([self.hand1,
                                             self.hand2],
                                            [self.board1,
                                             self.board2])
        self.cards_played += turn_data['cards_played']
        self.death += turn_data['Total_kill']
        return turn_data

    def get_engine_status(self) -> dict:
        return {'turns_simulated': self.turn,
                'strategy_used': self.strat.get_strategy_name(),
                'total_kills': self.death,
                'cards_played': self.cards_played}
