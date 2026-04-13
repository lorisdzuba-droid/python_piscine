from ex1 import Card, shuffle, randint
from ex1.SpellCard import SpellCard
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard


class Deck():
    deck = []

    def add_card(self, card: Card) -> None:
        self.deck.append(card)

    def remove_card(self, card_name: str) -> bool:
        i = 0
        for card in self.deck:
            if card['name'] == card_name:
                self.deck.pop(i)
                return True
            i += 1
        return False

    def shuffle(self) -> None:
        shuffle(self.deck)

    def draw_card(self) -> Card:
        i = randint(0, len(self.deck) - 1)
        return self.deck[i]

    def get_deck_stats(self) -> dict:
        spell = 0
        creature = 0
        artefact = 0
        cost = 0
        for card in self.deck:
            if isinstance(card, SpellCard):
                spell += 1
                cost += card.cost
            elif isinstance(card, ArtifactCard):
                artefact += 1
                cost += card.cost
            elif isinstance(card, CreatureCard):
                creature += 1
                cost += card.cost
        size = len(self.deck)
        cost = cost/size
        return {'total_cards': size, 'creatures': creature, 'spells': spell,
                'artifacts': artefact, 'avg_cost': cost}
