# noqa
class Player():
    """A player and his archivements."""

    def __init__(self):
        """Initialis."""
        self.archievement = set()

    def add(self, str):
        """Add archivements to the set of the instance.

        Args:
            str (set): a set of archivements
        """
        self.archievement = str


print("\n=== Achievement Tracker System ===\n")

alice = Player()
bob = Player()
charlie = Player()
alice.add({'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'})
bob.add({'first_kill', 'level_10', 'boss_slayer', 'collector', 'collector'})
charlie.add({'level_10', 'treasure_hunter', 'boss_slayer',
            'speed_demon', 'perfectionist'})
print(f"Player alice achievements: {alice.archievement}")
print(f"Player bob achievements: {bob.archievement}")
print(f"Player charlie achievements: {charlie.archievement}")

print("\n=== Achievement Analytics ===\n")
all_archi = alice.archievement | bob.archievement | charlie.archievement
print(f"All unique archivements: {all_archi}")
print(f"Total unique archivements: {len(all_archi)}\n")

print(f"Common to all players: \
{alice.archievement & bob.archievement & charlie.archievement}")
only_alice = alice.archievement - bob.archievement - charlie.archievement
only_bob = bob.archievement - alice.archievement - charlie.archievement
only_charlie = charlie.archievement - alice.archievement - bob.archievement
rare_achievements = only_alice | only_bob | only_charlie
print(f"Rare archivements (1 player): {rare_achievements}\n")
print(f"Alice vs Bob common: {alice.archievement & bob.archievement}")
print(f"Alice unique: {alice.archievement - bob.archievement}")
print(f"Bob unique: {bob.archievement - alice.archievement}")
