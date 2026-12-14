from ex1 import Healingfactory


if __name__ == "__main__":
    print("Testing Creature with healing capbility")
    print("base:")
    heal = Healingfactory()

    base = heal.creature_base()
    print(base.describe())
    print(base.attack())
    print(base.heal())
    print("envoled:")
    envolve = heal.creature_envoled()
    print(envolve.describe())
    print()
