from ex3.GameStrategy import GameStrategy
from ex0.CreatureCard import CreatureCard


class AggressiveStrategy(GameStrategy):

    def execute_turn(self, hand: list, battlefield: list) -> dict:
        mana = hand[0][1]
        deck = hand[0][0]
        cards = 0
        death = 0
        print("\n=== Player1 is playing aggressively ===\n")
        while mana > 0:
            low_cost = CreatureCard("voidling", 5, "common", 0, 1)
            for stat in deck['creature']:
                if low_cost.cost >= stat.cost:
                    low_cost = stat
            if mana >= low_cost.cost:
                print(low_cost.play({'play': 1}))
                cards += 1
                mana -= low_cost.cost
                battlefield[0].append(low_cost)
                if low_cost.name != "voidling":
                    deck['creature'].remove(low_cost)
            else:
                break
        mana = hand[1][1]
        deck = hand[1][0]
        print("\n=== Player2 is playing aggressively ===\n")
        while mana > 0:
            low_cost = CreatureCard("voidling", 5, "common", 0, 1)
            for stat in deck['creature']:
                if low_cost.cost >= stat.cost:
                    low_cost = stat
            if mana >= low_cost.cost:
                print(low_cost.play({'play': 1}))
                cards += 1
                mana -= low_cost.cost
                battlefield[1].append(low_cost)
                if low_cost.name != "voidling":
                    deck['creature'].remove(low_cost)
            else:
                break
        print("""\n=== Player1 attacks Player2 by
focusing his weak creatures ===\n""")
        battlefield[1] = self.prioritize_targets(battlefield[1])
        for card in battlefield[0]:
            if not battlefield[1]:
                break
            if battlefield[1][0] is not None:
                att = card.attack_target(battlefield[1][0])
                if att['combat_resolved'] is True:
                    death += 1
                    print(f"{card.name} killed {battlefield[1][0].name}")
                    battlefield[1].remove(battlefield[1][0])

        return {'Total_kill': death, 'cards_played': cards}

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        available_targets.sort(key=lambda x: x.health)
        return available_targets
