from ex0.creature import Creature
from ex1.capabilities import HealCapability


class Sproutling(Creature, HealCapability):

    def __init__(self):
        super().__init__("Sprouting", "Grass")

    def attack(self):
        return "Sproutling uses vine whip!"

    def heal(self):
        return "Sproutling heals itself for a small amount"


class Bloomelle(Creature, HealCapability):

    def __init__(self):
        super().__init__("Bloomelle", "Grass/fairy")

    def attack(self):
        return "Bloomelle uses Petal Dance!"

    def heal(self):
        return "Bloomelle heals itself and others for a large amount"
