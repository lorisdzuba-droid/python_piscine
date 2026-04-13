# noqa
import random
from typing import Any


class PixelDataGenerator:
    """Elegant data generator for gaming analytics exercises."""

    def __init__(self, seed: int = 42):
        """Initialize with reproducible seed for consistent testing."""
        random.seed(seed)
        self.players = ['alice', 'bob', 'charlie', 'diana', 'eve', 'frank']
        self.achievements = [
            'first_blood', 'level_master', 'speed_runner', 'treasure_seeker',
            'boss_hunter', 'pixel_perfect', 'combo_king', 'explorer'
        ]
        self.items = {
            'pixel_sword':
            {'type': 'weapon', 'value': 150, 'rarity': 'common'},
            'quantum_ring':
            {'type': 'accessory', 'value': 500, 'rarity': 'rare'},
            'health_byte':
            {'type': 'consumable', 'value': 25, 'rarity': 'common'},
            'data_crystal':
            {'type': 'material', 'value': 1000, 'rarity': 'legendary'},
            'code_bow':
            {'type': 'weapon', 'value': 200, 'rarity': 'uncommon'}
        }

    def _analytics_for_dashboard(self) -> dict[str, Any]:
        """Generate comprehensive data for comprehension exercises."""
        # Player statistics
        players_data = {
            player: {
                'level':
                random.randint(1, 50),
                'total_score':
                random.randint(1000, 10000),
                'sessions_played':
                random.randint(10, 100),
                'favorite_mode':
                random.choice(['casual', 'competitive', 'ranked']),
                'achievements_count':
                random.randint(1, len(self.achievements)),
                'achievement':
                random.choice(self.achievements)
            }
            for player in self.players
        }

        # Session data for comprehensions
        sessions = [
            {
                'player': random.choice(self.players),
                'duration_minutes': random.randint(5, 120),
                'score': random.randint(100, 3000),
                'mode': random.choice(['casual', 'competitive', 'ranked']),
                'completed': random.choice([True, False])
            }
            for _ in range(30)
        ]

        return {
            'players': players_data,
            'sessions': sessions,
            'game_modes': ['casual', 'competitive', 'ranked'],
            'achievements': self.achievements,
            'item': self.items
        }


def clean_print(d, indent=0):
    """Print a dict in a fancy way.

    Args:
        d (dict): the complex dict
        indent (int): incrementation needed for the print. Defaults to 0.
    """
    indent_str = " " * indent
    for key, value in d.items():
        if isinstance(value, dict):
            print(f"{indent_str}{key}:")
            clean_print(value, indent + 8)
        elif isinstance(value, list):
            print(f"{indent_str}{key}: [{', '.join(map(str, value))}]")
        else:
            print(f"{indent_str}{key}: {value}")


data = PixelDataGenerator()
print(data.players)
dashboard = data._analytics_for_dashboard()

""" create new list by filtering the highest score
and transforming that data"""
list_comp = [(x, data["total_score"]/10, data["favorite_mode"])
             for x, data in dashboard['players'].items()
             if data["total_score"] > 2000]

dict_comp = {
    mode: {
        'favorit_players': [player for player, data in
                            dashboard['players'].items() if
                            data['favorite_mode'] == mode],
        'avg_score': round(sum(s['score'] for s in dashboard['sessions']
                           if s['mode'] == mode) /
                           max(1, len([s for s in dashboard['sessions']
                               if s['mode'] == mode])), 2),
        'players_completed_session': {player:
                                      len([s for s in dashboard['sessions']
                                           if s['player'] == player
                                           and s['mode'] == mode
                                           and s['completed']]) for player in
                                      set(s['player'] for s in
                                          dashboard['sessions']
                                          if s['mode'] == mode)}
        }
    for mode in dashboard['game_modes']
            }


set_players = set(s['player'] for s in dashboard['sessions'])
set_achievements = {
    ach for ach in {d['achievement'] for d in dashboard['players'].values()}
    if list(d['achievement']
            for d in dashboard['players'].values()).count(ach) == 1
}


set_item = set(s for s in dashboard['item'])

print("=== Game Analytics Dashboard ===")
print("=== List Comprehension Examples ===")
if (list_comp):
    i = 0
    while i < len(list_comp):
        print(f"{list_comp[i][0]} a un score de "
              f"{list_comp[i][1]} en mode {list_comp[i][2]}")
        i += 1

print("=== Dict Comprehension Examples ===")
clean_print(dict_comp)
print("\n=== Set Comprehension Examples ===")
print(f"Unique players: {set_players}")
print(f"No duplicate items: {set_item}")
print(f"Unique achivement: {set_achievements}")

print("\n=== Combined Analysis ===")
print(f"Total players: {len(set_players)}")
print(f"Total unique achievements: {len(set_achievements)}")
avrg = round(sum(s['avg_score']
                 for s in dict_comp.values())/max(1, len(dict_comp.keys())))
print(f"Average score: {avrg}")
