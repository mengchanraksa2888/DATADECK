from ex0.creature import Creature
from ex1.capabilities import TransformCapability


class Shiftling(Creature, TransformCapability):

    def __init__(self):
        super().__init__("Shifling", "Normal")

    def attack(self):
        return "Shiftling attacks normally."

    def revert(self):
        return "Shifting return normal."

    def transform(self):
        return "Shiftling shifts into sharper form!"


class Morphagon(Creature, TransformCapability):

    def __init__(self):
        super().__init__("Morphagon", "Normal/Dragon")

    def attack(self):
        return "Morphagon attacks normally."

    def revert(self):
        return "Morphagon stabilizes its form."

    def transform(self):
        return "Morphagon morphs into a dragonic battle form!"
