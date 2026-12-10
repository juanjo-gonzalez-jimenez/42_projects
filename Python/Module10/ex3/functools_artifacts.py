from collections.abc import Callable
from typing import Any
import operator
import functools


def base_enchantment(power: int, element: str, target: str) -> str:
    return f"{element.capitalize()} enchantment on {target} ({power} power)"


def spell_reducer(spells: list[int], operation: str) -> int:

    op_dict: dict[str, Callable[[int, int], int]] = {
        "add": operator.add, "multiply": operator.mul,
        "max": max, "min": min}
    if not spells:
        return 0
    if operation not in op_dict:
        raise ValueError("This operation isnt in the registry")
    op = op_dict[operation]
    return functools.reduce(op, spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:

    return {"fire_enchant": functools.partial(base_enchantment, 50, "fire"),
            "ice_enchant": functools.partial(base_enchantment, 50, "ice"),
            "light_enchant": functools.partial(base_enchantment, 50, "light")}


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:

    if n < 0:
        raise ValueError("n cannot be negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    n = memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)
    return n


def spell_dispatcher() -> Callable[[Any], str]:

    @functools.singledispatch
    def base_function(data: Any) -> str:

        return "Unknown spell type"

    @base_function.register
    def number_function(damage: int) -> str:

        return f"{damage} damage"

    @base_function.register
    def str_function(enchant: str) -> str:

        return f"{enchant}"

    @base_function.register
    def list_function(spells: list) -> str:

        return f"{len(spells)} spells"

    return base_function


if __name__ == "__main__":

    # Ancient Library Test Data
    spell_powers = [47, 37, 26, 14, 14, 31]
    operations = ["add", "multiply", "max", "min"]
    fibonacci_tests = [18, 20, 12]

    print("Testing spell reducer...")
    for operation in operations:
        result = spell_reducer(spell_powers, operation)
        print(f"{operation.capitalize()}: {result}")
    print(f"Empty list: {spell_reducer([], 'add')}")
    try:
        spell_reducer(spell_powers, "divide")
    except ValueError as e:
        print(f"Error: {e}")
    print()
    print("Testing partial enchanter...")
    enchants = partial_enchanter(base_enchantment)
    for name, enchant in enchants.items():
        print(f"{name}: {enchant(target='Dragon')}")
    print()
    print("Testing memoized fibonacci...")
    for n in [0, 1] + fibonacci_tests:
        print(f"Fib({n}): {memoized_fibonacci(n)}")
    print(memoized_fibonacci.cache_info())
    print()
    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(f"Damage spell: {dispatcher(42)}")
    print(f"Enchantment: {dispatcher('fireball')}")
    print(f"Multi-cast: {dispatcher(['fireball', 'heal', 'shield'])}")
    print(dispatcher(3.5))
