import abc
from .creature import Creature
from . import entities


class CreatureFactory(abc.ABC):

    @abc.abstractmethod
    def create_base(self) -> Creature:

        ...

    @abc.abstractmethod
    def create_evolved(self) -> Creature:

        ...


class FlameFactory(CreatureFactory):

    def create_base(self) -> Creature:

        return entities.Flameling()

    def create_evolved(self) -> Creature:

        return entities.Pyrodon()


class TransformCreatureFactory(CreatureFactory):

    def create_base(self) -> Creature:

        return entities.Shiftling()

    def create_evolved(self) -> Creature:

        return entities.Morphagon()
