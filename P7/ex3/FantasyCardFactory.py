from ex3.CardFactory import CardFactory
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from ex0.Card import Card
from random import randint, choice, sample


class FantasyCardFactory(CardFactory):
    effect = ["damage", "heal"]
    artefact = ["Permanent: +1 mana per turn",
                "Permanent: +3 health to all friendly creatures"]
    creatures = [
                "Ash Dragon",
                "Spectral Wolf",
                "Stone Golem",
                "Golden Griffin",
                "Three-Headed Hydra",
                "Reborn Phoenix",
                "Abyssal Kraken",
                "Chained Minotaur",
                "Scaled Chimera",
                "Celestial Unicorn",
                "Petrifying Basilisk",
                "Venomous Wyvern",
                "Forest Spirit",
                "Mountain Giant",
                "Enchanting Mermaid",
                "Nocturnal Vampire",
                "Necromancer Lich",
                "Berserker Ogre",
                "Marble Gargoyle",
                "Fire Elemental"
                ]
    artifacts = [
                "Crown of Wisdom",
                "Sword of Destiny",
                "Amulet of Protection",
                "Staff of Power",
                "Shield of Invulnerability",
                "Ring of Invisibility",
                "Cloak of Shadows",
                "Boots of Speed",
                "Gauntlets of Strength",
                "Helm of Truth",
                "Orb of Divination",
                "Tome of Forbidden Knowledge",
                "Chalice of Life",
                "Mirror of Truth",
                "Hourglass of Time",
                "Key of Dimensions",
                "Crystal Ball",
                "Dragon Scale Armor",
                "Phoenix Feather Quill",
                "Golem Heart Gem"
                ]
    spells = [
             "Fireball",
             "Lightning Bolt",
             "Ice Wall",
             "Invisibility",
             "Teleportation",
             "Greater Healing",
             "Destructive Meteor",
             "Mind Control",
             "Time Stop",
             "Summon Demon",
             "Earthquake",
             "Poison Cloud",
             "Arcane Shield",
             "Polymorph",
             "Chain Lightning",
             "Blizzard",
             "Resurrection",
             "Magic Missile",
             "Dark Ritual",
             "Divine Protection"
             ]

    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        return CreatureCard(str(name_or_power), randint(1, 15), "common",
                            randint(1, 15), randint(1, 10))

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        return SpellCard(str(name_or_power), randint(1, 15), "common",
                         f"{choice(self.effect)} {randint(1, 5)}")

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        return ArtifactCard(str(name_or_power), randint(1, 15), "common",
                            randint(1, 5), f"{choice(self.artefact)}")

    def create_themed_deck(self, size: int) -> dict:
        creatures_list = []
        spell_list = []
        artifact_list = []
        try:
            if size < 3 or size > 60 or size % 3 != 0:
                raise Exception(f"size of {size} "
                                f"is not between 3 and 60 and divisible by 3")
            creatures = sample(self.creatures, k=int(size/3))
            for name in creatures:
                creatures_list.append(self.create_creature(name))
            spells = sample(self.spells, k=int(size/3))
            for name in spells:
                spell_list.append(self.create_spell(name))
            artefacts = sample(self.artifacts, k=int(size/3))
            for name in artefacts:
                artifact_list.append(self.create_artifact(name))
        except Exception as e:
            print(e)
        return {'creature': creatures_list,
                'spell': spell_list,
                'artifact': artifact_list}

    def get_supported_types(self) -> dict:
        return {'unit': "fantasy_creature", 'effects': "fantasy_spells",
                "items": "fantasy_artifacts"}
