from ex4 import (
    BattleStrategy,
    NormalStrategy,
    AgressiveStrategy,
    BattleError,
)
from ex3 import FlameFactory, TransformCreatureFactory, CreatureFactory
from ex3.creature import Creature


def battle(entity_list: list[tuple[CreatureFactory, BattleStrategy]]) -> None:

    str_list: list[str] = []
    entities: list[tuple[Creature, BattleStrategy]] = []
    for factory, strategy in entity_list:
        base = factory.create_base()
        entities.append((base, strategy))
        strat_name = strategy.get_name()
        pieces = f"({base.get_name()}+{strat_name})"
        str_list.append(pieces)
    final_str = ", ".join(str_list)
    print(f"[{final_str}]")
    print("*** Tournament ***")
    print(f"{len(entity_list)} opponents involved\n")
    for i in range(len(entities)):
        for j in range(i + 1, len(entities)):
            try:
                p1, s1 = entities[i]
                p2, s2 = entities[j]
                print(p1.describe())
                print(" vs.")
                print(p2.describe())
                print(" now fight!")
                s1.act(p1)
                s2.act(p2)
                print()
            except BattleError as e:
                print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":

    flame_entities = FlameFactory()
    transforming_entities = TransformCreatureFactory()
    normal = NormalStrategy()
    agressive = AgressiveStrategy()
    battle_list: list[tuple[CreatureFactory, BattleStrategy]] = []
    battle_list = [(flame_entities, normal),
                   (transforming_entities, agressive)]
    print("Tournament 0 (basic)")
    battle(battle_list)
    battle_list = [(transforming_entities, agressive),
                   (flame_entities, agressive)]
    print("Tournament 1 (error)")
    battle(battle_list)
