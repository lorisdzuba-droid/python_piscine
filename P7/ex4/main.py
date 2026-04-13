from ex4.TournamentPlatform import TournamentPlatform
from ex4.TournamentCard import TournamentCard


tournament = TournamentPlatform()
fire_dragon = TournamentCard("Fire Dragon", 5, "rare", 12, 9)
ice_wizard = TournamentCard("Ice Wizard", 6, "rare", 7, 5)

print("\n=== DataDeck Tournament Platform ===\n")
print("Registering Tournament Cards...\n")

print(tournament.register_card(fire_dragon))
print(tournament.register_card(ice_wizard))
print("\nCreating tournament match...")
print("Match result:", end="")
print(tournament.create_match(fire_dragon.id, ice_wizard.id))

print("\nTournament Leaderboard:")
board = tournament.get_leaderboard()
i = 0
for card in board:
    print(f"{i + 1}. {card.name} - Rating: "
          f"{card.rating} ({card.win}-{card.lose})")
    i += 1

print("\nPlatform Report:")
print(tournament.generate_tournament_report())

print(fire_dragon.get_rank_info())
print(fire_dragon.defend(10))
