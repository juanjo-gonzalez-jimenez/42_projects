import abc


class TransformCapability(abc.ABC):

    def __init__(self) -> None:
        self._transformed = False

    @abc.abstractmethod
    def transform(self) -> str:

        ...

    @abc.abstractmethod
    def revert(self) -> str:

        ...
