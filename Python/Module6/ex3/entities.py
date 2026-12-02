from .creature import Creature
from .ability import TransformCapability


class Flameling(Creature):

    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:

        return f"{self._name} uses Ember!"


class Pyrodon(Creature):

    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:

        return f"{self._name} uses Flamethrower!"


class Shiftling(Creature, TransformCapability):

    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:

        if not self._transformed:
            return f"{self._name} attacks normally"
        else:
            return f"{self._name} performs a boosted strike!"

    def transform(self) -> str:

        self._transformed = True
        return f"{self._name} shifts into a sharper form!"

    def revert(self) -> str:

        self._transformed = False
        return f"{self._name} returns to normal."


class Morphagon(Creature, TransformCapability):

    def __init__(self) -> None:
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:

        if not self._transformed:
            return f"{self._name} attacks normally"
        else:
            return f"{self._name} unleashes a devastating morph strike!"

    def transform(self) -> str:

        self._transformed = True
        return f"{self._name} shifts into a dragonic battle form!"

    def revert(self) -> str:

        self._transformed = False
        return f"{self._name} stabilizes its form"
