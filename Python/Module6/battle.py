from ex3 import FlameFactory, TransformCreatureFactory, CreatureFactory


def entity_creation(factory: CreatureFactory) -> None:

    print("Testing Factory")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    print(f"{evolved.describe()}")
    print(f"{evolved.attack()}")


def base_battle(
    flame_entity: FlameFactory, transforming_entity: TransformCreatureFactory
) -> None:

    base_flame = flame_entity.create_base()
    base_transforming = transforming_entity.create_base()
    print("Testing battle")
    print(f"{base_flame.describe()}")
    print(" vs.")
    print(f"{base_transforming.describe()}")
    print(" fight!")
    print(f"{base_flame.attack()}")
    print(f"{base_transforming.attack()}")


if __name__ == "__main__":

    flame_entities = FlameFactory()
    transforming_entities = TransformCreatureFactory()
    entity_creation(flame_entities)
    print()
    entity_creation(transforming_entities)
    print()
    base_battle(flame_entities, transforming_entities)
