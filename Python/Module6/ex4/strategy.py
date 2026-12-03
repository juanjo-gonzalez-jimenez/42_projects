import abc
from ex3.creature import Creature
from ex3.ability import TransformCapability


class BattleError(Exception):

    pass


class BattleStrategy(abc.ABC):

    @abc.abstractmethod
    def act(self, creature: Creature) -> None:

        ...

    @abc.abstractmethod
    def is_valid(self, creature: Creature) -> bool:

        ...

    @abc.abstractmethod
    def get_name(self) -> str:

        ...


class NormalStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:

        if self.is_valid(creature):
            print(creature.attack())
        else:
            raise BattleError(f"Invalid creature {creature.get_name()} "
                              "for this normal strategy")

    def is_valid(self, creature: Creature) -> bool:

        return isinstance(creature, Creature)

    def get_name(self) -> str:

        return "Normal"


class AgressiveStrategy(BattleStrategy):

    def act(self, creature: Creature) -> None:

        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
        else:
            raise BattleError(f"Invalid creature {creature.get_name()} for"
                              " this aggresive strategy")

    def is_valid(self, creature: Creature) -> bool:

        return isinstance(creature, TransformCapability)

    def get_name(self) -> str:

        return "Agressive"
