from collections.abc import Callable


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def shield(target: str, power: int) -> str:
    return f"Shield protects {target} with {power} armor"


def is_strong(target: str, power: int) -> bool:
    return power >= 20


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:

    def combined_spell(target: str, power: int) -> tuple[str, str]:

        return (spell1(target, power), spell2(target, power))

    return combined_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:

    def amplificate_power(target: str, power: int) -> str:

        return base_spell(target, power * multiplier)

    return amplificate_power


def conditional_caster(condition: Callable, spell: Callable) -> Callable:

    def casting_conditional(target: str, power: int) -> str:

        if condition(target, power):
            return spell(target, power)
        else:
            return "Spell fizzled"

    return casting_conditional


def spell_sequence(spells: list[Callable]) -> Callable:

    def spell_list_sequence(target: str, power: int) -> list[str]:

        spell_list: list[str] = []
        for spell in spells:
            spell_list.append(spell(target, power))
        return spell_list

    return spell_list_sequence


if __name__ == "__main__":

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    first, second = combined("Dragon", 10)
    print(f"Combined spell result: {first}, {second}")

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print("Original: 10, Amplified: 30")
    print(fireball("Goblin", 10))
    print(mega_fireball("Goblin", 10))

    print("Testing conditional caster...")
    strong_heal = conditional_caster(is_strong, heal)
    print(strong_heal("Knight", 25))
    print(strong_heal("Knight", 5))

    print("Testing spell sequence...")
    sequence = spell_sequence([fireball, heal, shield])
    for result in sequence("Wizard", 15):
        print(result)
