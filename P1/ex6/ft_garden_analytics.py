
"""ex6 of module 1 python."""


class Plant:
    """class that store name season and price of the object."""

    def __init__(self, name, season, price):
        """Initialise an instance of class plant.

        Args:
            name (str): name of the plant
            season (str): season of planting
            price (int): price of the plant
        """
        self.name = name
        self.season = season
        self.price = price

    def get_season(self):
        """Return the season.

        Returns:
            str: season of planting
        """
        return self.season

    def __str__(self):
        """Change the print outpout of the class.

        Returns:
            _type_: _description_
        """
        return (f"- {self.name}: planted in {self.season}, cost {self.price}€")


class FloweringPlant(Plant):
    """Class that inherite from plant and add a flowering boolean.

    Args:
        Plant (): class that store name season and price of the object
    """

    def __init__(self, name, season, price, flowering):
        """Initialise an instance.

        Args:
            name (_type_): _description_
            season (_type_): _description_
            price (_type_): _description_
            flowering (_type_): _description_
        """
        self.flowering = flowering
        super().__init__(name, season, price)

    def __str__(self):
        """Cahnge print outpout.

        Returns:
            str: string outpout for the print call
        """
        return (super().__str__() + f", \
{'(blooming)'if self.flowering is True else '(closed)'}")


class PrizeFlower(FloweringPlant):
    """Classe that inherite from FloweringPlant and add a medal and points.

    Args:
        FloweringPlant (Plant): class that inherite from Plant
    """

    def __init__(self, name, season, price, flowering, medal, points):
        """Initialise an instance of PrizeFlower.

        Args:
            name (str): name
            season (str): seanson of planting
            price (int): price of the plant
            flowering (bool): _description_
            medal (_type_): _description_
            points (_type_): _description_
        """
        self.medal = medal
        self.points = points
        super().__init__(name, season, price, flowering)

    def __str__(self):
        """Magique method that changes the print.

        Returns:
            str: information on the plant
        """
        return (super().__str__() + f", Medal: \
{self.medal}, Prize points: {self.points}")


class GardenManager:
    """Class that manage the gardens and have a nested class GardenStats.

    Returns:
        list: all the gardens managed by the class
    """

    manage = []

    class GardenStats:
        """Class that store stat methodes."""

        def __init__(self, garden):
            """Initialise an instance.

            Args:
                garden (class): garden that stores plants
            """
            self.garden = garden

        def calculate(self):
            """Calculate all the stats i need for a specifique garden.

            Returns:
                dict: dict of the stats
            """
            plants = self.garden.get_plant()
            stats = {
                'Total_plants': len(plants),
                'Total_price': self.garden.cost,
                'Count_seasons': self.count_plant_seasons(plants),
                'Total_points': self.count_points(plants),
                'Count_medals': self.count_medals(plants),
                'Count_flowers': self.count_flower(plants)
            }
            return stats

        def count_plant_seasons(self, plants):
            """Count the number of plants for each seasons.

            Args:
                plants (class): plant class that store the season

            Returns:
                dict: a count of all the season
            """
            counts = {'winter': 0, 'summer': 0, 'fall': 0, 'spring': 0}
            for plant in plants:
                counts[plant.get_season()] += 1
            return counts

        def count_points(self, plants):
            """Count the total amount of points in a garden.

            Args:
                plants (class): plant class that store points

            Returns:
                float: total amount of points
            """
            total_points = 0
            for plant in plants:
                if isinstance(plant, PrizeFlower):
                    total_points += plant.points
            return total_points

        def count_medals(self, plants):
            """Count medals in the garden by type.

            Args:
                plants (class): plant class that store medal

            Returns:
                dict: amount of each medals
            """
            counts = {'gold': 0, 'silver': 0, 'bronze': 0}
            for plant in plants:
                if isinstance(plant, PrizeFlower):
                    counts[plant.medal] += 1
            return counts

        def count_flower(self, plants):
            """Count flowers and there blooming status.

            Args:
                plants (class): stores a bool for blooming flower

            Returns:
                dict: count the flowers and the blooming ones
            """
            count = {'flower': 0, 'blooming': 0}
            for plant in plants:
                if isinstance(plant, FloweringPlant):
                    count['flower'] += 1
                    if plant.flowering:
                        count['blooming'] += 1
            return count

    @staticmethod
    def steal(stealer, victime):
        """Steals the first flower of victime and gives it to stealer.

        Args:
            stealer (Garden): stores plants
            victime (Garden): stores plants
        """
        for garden in GardenManager.manage:
            if garden.name == victime.name:
                if not victime.plants:
                    print(f"{victime.name} has nothing to steal!")
                stolen = victime.plants.pop(0)
                stealer.plants.append(stolen)
                print(f"{stealer.name} stole a "
                      f"{stolen.name} from {victime.name}\n")

    @classmethod
    def add_garden(cls, garden):
        """Add a garden to the GardenManager manage list.

        Args:
            garden (class): stores plants
        """
        cls.manage.append(garden)

    @staticmethod
    def create_garden_network(list):
        """Split the names in list and create a \
        garden for each that is stored in the GardenManager.

        Args:
            list (str): names <name1,name2,...>

        Returns:
            Garden: a garden class per name provided
        """
        gardens = []
        for name in list.split(','):
            if name:
                garden = Garden.create_garden(name)
                gardens.append(garden)
        return gardens


class Garden:
    """Store plant informations for the owners of a garden.

    Returns:
        float: number of plant in all gardens
    """

    count_plant = 0

    def __init__(self, name):
        """Initialise a garden class.

        Args:
            name (str): name of hte owner
        """
        self.name = name
        self.plants = []
        self.plant_count = 0
        self.cost = 0

    def add_plant(self, plant):
        """Add a plant to the garden instance and count \
        the amount of plant and there total cost.

        Args:
            plant (Plant): a class that stores info on the plant
        """
        self.plants.append(plant)
        self.plant_count += 1
        self.cost += plant.price
        Garden.count()
        print(f"Added {plant.name} to {self.name}")

    def get_plant(self):
        """Get fonction for all the plants in a garden.

        Returns:
            list: all the plant from this instance
        """
        return self.plants

    @classmethod
    def count(cls):
        """Add a count to the global plant count."""
        cls.count_plant += 1

    @classmethod
    def create_garden(cls, name):
        """Create a garden and add send it to the add_garden method.

        Args:
            name (str): name of the owner

        Returns:
            Garden: class garden that stores plants
        """
        garden = cls(name)
        GardenManager.add_garden(garden)
        return garden


def clean_print(stats, ind: int = 0):
    """Print in a nice way a stat block.

    Args:
        stats (dict): stats about a garden
        ind (int): increment for the print. Defaults to 0.
    """
    indent = ind * " "
    for key, value in stats.items():
        print(f"{indent}{key}: {value}")


def garden_demo():
    """Demo for all the fonctions and class in this fille."""
    print("=== Garden Management System Demo ===")
    names = "alice,bob"
    alice, bob = GardenManager.create_garden_network(names)
    size = len(names.split(','))
    print(f"{size} gardens created "
          f"{[GardenManager.manage[i].name for i in range(0, size)]}\n")
    corn = Plant("corn", "spring", 2)
    Prize_rose = PrizeFlower("rose", "summer", 60, True, "silver", 350)
    Prize_sunflower = PrizeFlower("sunflower", "winter", 90, True, "gold", 600)
    tulipe = FloweringPlant("tulipe", "fall", 32, False)
    bob.add_plant(Prize_rose)
    bob.add_plant(Prize_sunflower)
    bob.add_plant(corn)
    alice.add_plant(corn)
    alice.add_plant(tulipe)

    print("\n=== Alice is trying to steal a plant from bob===")
    GardenManager.steal(alice, bob)
    print("=== Garden Report ===\n")
    print("=== Alice's Garden Report ===")
    for plant in alice.plants:
        print(plant)
    alice_stat = GardenManager.GardenStats(alice)
    alice_stat = alice_stat.calculate()
    print("\n")
    clean_print(alice_stat, 10)
    print("\n=== Bob's Garden Report ===")
    for plant in bob.plants:
        print(plant)
    bob_stat = GardenManager.GardenStats(bob)
    bob_stat = bob_stat.calculate()
    print("\n")
    clean_print(bob_stat, 10)
    print(f"\nTotal plants in all gardens managed: {Garden.count_plant}")


garden_demo()
