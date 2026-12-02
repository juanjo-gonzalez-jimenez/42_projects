from ex3 import TransformCreatureFactory
from ex3.ability import TransformCapability


if __name__ == "__main__":

    factory = TransformCreatureFactory()
    base = factory.create_base()
    evolved = factory.create_evolved()
    print("Testing Creature with transform capability")
    print(" base:")
    if isinstance(base, TransformCapability):
        print(base.describe())
        print(base.attack())
        print(base.transform())
        print(base.attack())
        print(base.revert())
    print(" evolved:")
    if isinstance(evolved, TransformCapability):
        print(evolved.describe())
        print(evolved.attack())
        print(evolved.transform())
        print(evolved.attack())
        print(evolved.revert())
