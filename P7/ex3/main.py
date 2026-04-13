from ex3.GameEngine import GameEngine
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy


game = GameEngine()
strat = AggressiveStrategy()
factory = FantasyCardFactory()
print("=== DataDeck Game Engine ===")
game.configure_engine(factory, strat)
game.simulate_turn()
game.simulate_turn()
print("\nGame Report:")
print(game.get_engine_status())
