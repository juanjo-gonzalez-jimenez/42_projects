import abc


class Creature(abc.ABC):

    def __init__(self, name: str, type: str) -> None:
        self._name = name
        self._type = type

    @abc.abstractmethod
    def attack(self) -> str:

        ...

    def describe(self) -> str:

        return f"{self._name} is a {self._type} type Creature"

    def get_name(self) -> str:

        return self._name
