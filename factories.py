from ex0.factories import CreatureFactory
from ex1.healing_creatures import Sproutling, Bloomelle
from ex1.transform_creatures import Shiftling, Morphagon


class Healingfactory(CreatureFactory):
    def creature_base(self):
        return Sproutling()

    def creature_envoled(self):
        return Bloomelle()


class Transformfactory(CreatureFactory):

    def creature_base(self):
        return Shiftling()

    def creature_envoled(self):
        return Morphagon()