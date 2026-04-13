from tools.card_generator import CardGenerator
from ex0.CreatureCard import CreatureCard


manage = CardGenerator()
card1 = manage.get_random_creature()
card2 = manage.get_random_creature()
mana = 6
creature1 = CreatureCard(card1['name'],
                         card1['cost'],
                         card1['rarity'],
                         card1['attack'], card1['health'])
creature2 = CreatureCard(card2['name'],
                         card2['cost'],
                         card2['rarity'],
                         card2['attack'], card2['health'])

print("CreatureCard Info:")
print(creature1.get_card_info())
if creature1.is_playable(mana):
    mana -= creature1.cost
    print("Playable: True")
    p = creature1.play({'effect': ""})
    print(f"Play result: {p}")
else:
    print("Playable : False")
print(f"{creature1.name} attack {creature2.name}:")
print(f"Attack result: {creature1.attack_target(creature2)}")
