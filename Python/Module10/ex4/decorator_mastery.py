from collections.abc import Callable
import functools
from typing import Any
import time


def spell_timer(func: Callable) -> Callable:

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:

        print(f"Casting {func.__name__}...")
        start_time = time.perf_counter()
        func_result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"Spell completed in {end_time - start_time:.3f} seconds")
        return func_result

    return wrapper


@spell_timer
def fireball() -> str:

    time.sleep(0.1)
    return "Fireball cast!"


def power_validator(min_power: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:

            if "power" in kwargs:
                power = kwargs["power"]
            else:
                power = args[-1]
            if power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"

        return wrapper

    return decorator


@power_validator(10)
def lightning(spell_name: str, power: int) -> str:
    return f"{spell_name} strikes with {power} power"


def retry_spell(max_attempts: int) -> Callable:

    def decorator(func: Callable) -> Callable:

        @functools.wraps(func)
        def attempt_wrapper(*args: Any, **kwargs: Any) -> Any:

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print("Spell failed, retrying... (attempt "
                              f"{attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"

        return attempt_wrapper

    return decorator


@retry_spell(3)
def unstable_spell() -> str:
    raise ValueError("The spell backfired")


@retry_spell(3)
def waaagh_spell() -> str:
    return "Waaaaaaagh spelled !"


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:

        str_length = len(name)
        for char in name:
            if not char.isalpha() and char != " ":
                return False
        if str_length >= 3:
            return True
        else:
            return False

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:

        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":

    # Master's Tower Test Data
    test_powers = [20, 27, 24, 24]
    spell_names = ["darkness", "heal", "blizzard", "earthquake"]
    mage_names = ["Ember", "Morgan", "Phoenix", "Rowan", "Nova", "Casey"]
    invalid_names = ["Jo", "A", "Alex123", "Test@Name"]

    print("Testing spell timer...")
    result = fireball()
    print(f"Result: {result}")

    print("Testing power validator...")
    for spell, power in zip(spell_names, test_powers):
        print(lightning(spell.capitalize(), power))
    print(lightning("Lightning", 5))

    print("Testing retrying spell...")
    print(unstable_spell())
    print(waaagh_spell())

    print("Testing MageGuild...")
    for name in mage_names + invalid_names:
        print(f"{name}: {MageGuild.validate_mage_name(name)}")
    guild = MageGuild()
    for spell, power in zip(spell_names, test_powers):
        print(guild.cast_spell(spell.capitalize(), power))
    print(guild.cast_spell("Lightning", 5))
