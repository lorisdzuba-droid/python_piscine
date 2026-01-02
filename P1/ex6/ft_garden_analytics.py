#!/usr/bin/env python3

class Plant:

    def __init__(self, name, height, age):
        self._name = name
        self._height = height
        self._age = age
        self._growth_rate = 1

    def grow(self, amount=None):
        growth = amount if amount is not None else self._growth_rate
        self._height += growth
        return growth

    def get_info(self):
        return f"{self._name}: {self._height}cm"

    def get_type(self):
        return "regular"

    @property
    def name(self):
        return self._name

    @property
    def height(self):
        return self._height

    @property
    def age(self):
        return self._age

    @property
    def growth_rate(self):
        return self._growth_rate

    @growth_rate.setter
    def growth_rate(self, value):
        if value > 0:
            self._growth_rate = value
        else:
            print("Growth rate must be positive!")


class FloweringPlant(Plant):

    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self._color = color
        self._is_blooming = False
        self._growth_rate = 1.2

    def bloom(self):
        self._is_blooming = True
        return f"{self._name} is blooming with {self._color} flowers"

    def get_info(self):
        bloom_status = " (blooming)" if self._is_blooming else ""
        return (f"{self._name}: {self._height}cm, "
                f"{self._color} flowers{bloom_status}")

    def get_type(self):
        return "flowering"

    @property
    def color(self):
        return self._color

    @property
    def is_blooming(self):
        return self._is_blooming


class PrizeFlower(FloweringPlant):

    def __init__(self, name, height, age, color, prize_points):
        super().__init__(name, height, age, color)
        self._prize_points = prize_points
        self._growth_rate = 1.5

    def compete(self):
        return (f"{self._name} is competing with"
                f" {self._prize_points} prize points")

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, Prize points: {self._prize_points}"

    def get_type(self):
        return "prize flowers"

    @classmethod
    def create_champion_flower(cls, name):
        return cls(name, height=100, age=365, color="gold", prize_points=100)

    @property
    def prize_points(self):
        return self._prize_points

    @prize_points.setter
    def prize_points(self, value):
        if value >= 0:
            self._prize_points = value
        else:
            print("Prize points cannot be negative!")


class GardenManager:

    class GardenStats:

        def __init__(self, garden):
            self._garden = garden

        def calculate_statistics(self):
            plants = self._garden.get_plants()

            stats = {
                'total_plants': len(plants),
                'total_height': sum(p.height for p in plants),
                'total_growth': sum(p.growth_rate for p in plants),
                'plant_types': self._count_plant_types(plants),
                'average_height': self._calculate_average(plants, 'height'),
                'average_age': self._calculate_average(plants, 'age'),
                'garden_score': self._calculate_garden_score(plants)
            }

            return stats

        def _count_plant_types(self, plants):
            counts = {'regular': 0, 'flowering': 0, 'prize flowers': 0}
            for plant in plants:
                counts[plant.get_type()] += 1
            return counts

        def _calculate_average(self, plants, attribute):
            if not plants:
                return 0
            total = sum(getattr(p, attribute) for p in plants)
            return total / len(plants)

        def _calculate_garden_score(self, plants):
            score = 0
            for plant in plants:
                score += plant.height/10
                if hasattr(plant, 'prize_points'):
                    score += plant.prize_points * 2
                if hasattr(plant, 'is_blooming') and plant.is_blooming:
                    score += 50
            return score

    def __init__(self):
        self._gardens = {}
        self._total_gardens_created = 0

    def add_garden(self, garden_name, garden):
        self._gardens[garden_name] = garden
        print(f"Created garden: {garden_name}")
        return True

    def get_garden(self, garden_name):
        return self._gardens.get(garden_name)

    def grow_all_gardens(self):
        total_growth = 0
        for garden_name, garden in self._gardens.items():
            print(f"\n{garden_name} is helping all plants grow...")
            garden.grow_all_plants()
            total_growth += garden.total_growth_today
        return total_growth

    def generate_reports(self):
        reports = {}
        for garden_name, garden in self._gardens.items():
            stats_helper = self.GardenStats(garden)
            reports[garden_name] = {
                'garden_info': garden.get_info(),
                'stats': stats_helper.calculate_statistics()
            }
        return reports

    @classmethod
    def create_garden_network(cls):
        manager = cls()
        return manager

    @staticmethod
    def validate_plant_data(name, height, age):
        issues = []
        if not name or len(name.strip()) == 0:
            issues.append("Plant name cannot be empty")
        if height < 0:
            issues.append("Plant height cannot be negative")
        if age < 0:
            issues.append("Plant age cannot be negative")
        return len(issues) == 0, issues

    @property
    def total_gardens(self):
        return len(self._gardens)

    @property
    def garden_names(self):
        return list(self._gardens.keys())


class Garden:

    def __init__(self, name):
        self._name = name
        self._plants = []
        self._total_growth_today = 0

    def add_plant(self, plant):
        self._plants.append(plant)
        print(f"Added {plant.name} to {self._name}'s garden")
        return True

    def grow_all_plants(self):
        self._total_growth_today = 0
        for plant in self._plants:
            growth = plant.grow()
            self._total_growth_today += growth
            print(f"{plant.name} grew {growth:.1f}cm")
        return self._total_growth_today

    def get_info(self):
        plant_list = "\n".join([f"- {plant.get_info()}"
                                for plant in self._plants])
        return (f"=== {self._name}'s Garden Report "
                f"===\nPlants in garden:\n{plant_list}")

    @property
    def name(self):
        return self._name

    @property
    def plants(self):
        return self._plants

    @property
    def total_growth_today(self):
        return self._total_growth_today

    def get_plants(self):
        return self._plants


def main():
    print("=== Garden Management System Demo ===\n")

    manager = GardenManager.create_garden_network()

    alice_garden = Garden("Alice")
    bob_garden = Garden("Bob")

    manager.add_garden("alice", alice_garden)
    manager.add_garden("bob", bob_garden)

    oak = Plant("Oak Tree", 100, 365)

    rose = FloweringPlant("Rose", 25, 60, "red")
    rose.bloom()

    sunflower = PrizeFlower.create_champion_flower("Sunflower")
    sunflower.prize_points = 10
    sunflower.bloom()

    tulip = FloweringPlant("Tulip", 15, 45, "yellow")
    cactus = Plant("Cactus", 10, 180)

    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)

    bob_garden.add_plant(tulip)
    bob_garden.add_plant(cactus)

    print(f"\n{alice_garden.name} is helping all plants grow...")
    alice_garden.grow_all_plants()

    is_valid, issues = GardenManager.validate_plant_data("Test", -5, 30)
    print(f"\nHeight validation test: {is_valid}")
    if issues:
        print(f"Issues found: {issues}")

    reports = manager.generate_reports()

    for garden_name, report in reports.items():
        print(f"\n{report['garden_info']}")
        stats = report['stats']
        print(f"\nPlants added: {stats['total_plants']}")
        print(f"Total growth today: {stats['total_growth']:.1f}cm")
        print(f"Plant types: {stats['plant_types']['regular']} regular, "
              f"{stats['plant_types']['flowering']} flowering, "
              f"{stats['plant_types']['prize flowers']} prize flowers")
        print(f"Average height: {stats['average_height']:.1f}cm")
        print(f"Average age: {stats['average_age']:.1f} days")
        print(f"Garden score: {stats['garden_score']:.0f}")

    print("\n=== Manager Statistics ===")
    print(f"Total gardens managed: {manager.total_gardens}")
    print(f"Garden names: {', '.join(manager.garden_names)}")


if __name__ == "__main__":
    main()
