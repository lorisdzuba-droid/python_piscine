from ex1 import CardGenerator, SpellCard, Deck, CreatureCard, ArtifactCard


generator = CardGenerator()
cards = generator.generate_random_deck(10)
deck = Deck()
for card in cards:
    if 'effect_type' in card:
        deck.add_card(SpellCard(card['name'],
                                card['cost'],
                                card['rarity'],
                                card['effect_type']))
    elif 'durability' in card:
        deck.add_card(ArtifactCard(card['name'],
                                   card['cost'],
                                   card['rarity'],
                                   card['durability'],
                                   card['effect']))
    else:
        deck.add_card(CreatureCard(card['name'],
                                   card['cost'],
                                   card['rarity'],
                                   card['attack'],
                                   card['health']))
print("\n=== DataDeck Deck Builder ===\n")
print("Building deck with different card types...")
print(f"Deck stats: {deck.get_deck_stats()}")
print("Drawing and playing cards:\n")
drow = deck.draw_card()
typ = str(type(drow))
print(f"Drew: {drow.name} ({typ.split('.')[-2]})")
print(f"Play result: {drow.play(drow.get_card_info())}")
drow = deck.draw_card()
typ = str(type(drow))
print(f"\nDrew: {drow.name} ({typ.split('.')[-2]})")
print(f"Play result: {drow.play(drow.get_card_info())}")
drow = deck.draw_card()
typ = str(type(drow))
print(f"\nDrew: {drow.name} ({typ.split('.')[-2]})")
print(f"Play result: {drow.play(drow.get_card_info())}")
