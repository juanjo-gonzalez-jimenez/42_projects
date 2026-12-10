from collections.abc import Callable


def mage_counter() -> Callable:

    counter: int = 0

    def counter_mage() -> int:

        nonlocal counter
        counter += 1
        return counter

    return counter_mage


def spell_accumulator(initial_power: int) -> Callable:

    total_power = initial_power

    def accumulate_power(power: int) -> int:

        nonlocal total_power
        total_power += power
        return total_power

    return accumulate_power


def enchantment_factory(enchantment_type: str) -> Callable:

    def item_enchantment(item: str) -> str:

        return f"{enchantment_type} {item}"

    return item_enchantment


def memory_vault() -> dict[str, Callable]:

    mem_dict: dict[str, int] = {}

    def store(key: str, value: int) -> None:

        mem_dict[key] = value

    def recall(key: str) -> str | int:

        if key in mem_dict:
            return mem_dict[key]
        else:
            return "Memory not found"

    return {"store": store, "recall": recall}


if __name__ == "__main__":

    # Memory Depths Test Data
    initial_powers = [79, 76, 70]
    power_additions = [9, 12, 7, 7, 13]
    enchantment_types = ["Flowing", "Radiant", "Flaming"]
    items_to_enchant = ["Staff", "Wand", "Shield", "Armor"]

    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("Testing spell accumulator...")
    base = initial_powers[0]
    accumulator = spell_accumulator(base)
    for addition in power_additions:
        print(f"Base {base}, add {addition}: {accumulator(addition)}")

    print("Testing enchantment factory...")
    for enchantment, item in zip(enchantment_types, items_to_enchant):
        enchant = enchantment_factory(enchantment)
        print(enchant(item))

    print("Testing memory vault...")
    vault = memory_vault()
    for item, power in zip(items_to_enchant, initial_powers):
        vault["store"](item, power)
        print(f"Store '{item}' = {power}")
    print(f"Recall 'Staff': {vault['recall']('Staff')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")
