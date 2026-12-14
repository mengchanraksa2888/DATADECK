from ex0.factories import FlamlingFactory, AquabubFactory


def test_fac(factory):
    print("\nTesting factory")

    base = factory.creature_base()

    print(base.describe())
    print(base.attack())

    envolved = factory.creature_envoled()
    print(envolved.describe())
    print(envolved.attack())


def battle(fac1, fac2):
    print("\nTesting battle")
    c1 = fac1.creature_base()
    c2 = fac2.creature_base()

    print(c1.describe())
    print("vs.")
    print(c2.describe())
    print("fight!")
    print(c1.attack())
    print(c2.attack())


def main():

    flam_fac = FlamlingFactory()
    Aqua_fac = AquabubFactory()

    test_fac(flam_fac)
    test_fac(Aqua_fac)
    battle(flam_fac, Aqua_fac)


if __name__ == "__main__":
    main()
