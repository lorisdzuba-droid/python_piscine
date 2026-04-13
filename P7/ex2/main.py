from ex2.EliteCard import EliteCard
from tools.card_generator import CardGenerator

supercard = EliteCard("Balrog", 12, "SSS+", 5, 5, "melee")

print(f"Playing {supercard.play({})['name']} ({supercard.play({})['type']})")

gener = CardGenerator()
target = gener.get_random_creature()
target2 = gener.get_random_creature()
attack = target['attack']
print("\nCombat phase:")
print(f"Attack result: {supercard.attack(target)}")
print(f"Defense result: {supercard.defend(attack)}")
print("\nMagic phase:")
print(f"Spell cast: "
      f"{supercard.cast_spell('Fireball',[target['name'], target2['name']])}")
print(f"Mana channel: {supercard.channel_mana(3)}")
