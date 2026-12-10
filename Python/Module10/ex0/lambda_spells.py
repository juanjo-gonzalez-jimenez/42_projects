def artifact_sorter(artifacts: list[dict]) -> list[dict]:

    return sorted(artifacts, key=lambda item: item["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:

    return list(filter(lambda item: item["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:

    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[dict]) -> dict:

    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    max_power = max(mages, key=lambda mage: mage["power"])["power"]
    min_power = min(mages, key=lambda mage: mage["power"])["power"]
    average_power = sum(map(lambda item: item["power"], mages)) / len(mages)
    return {"max_power": max_power, "min_power": min_power,
            "avg_power": round(average_power, 2)}


if __name__ == "__main__":

    artifacts = [
        {"name": "Ice Wand", "power": 98, "type": "armor"},
        {"name": "Wind Cloak", "power": 84, "type": "armor"},
        {"name": "Water Chalice", "power": 65, "type": "accessory"},
        {"name": "Shadow Blade", "power": 117, "type": "weapon"},
    ]
    mages = [
        {"name": "Alex", "power": 90, "element": "lightning"},
        {"name": "Ember", "power": 66, "element": "fire"},
        {"name": "Phoenix", "power": 52, "element": "fire"},
        {"name": "Jordan", "power": 66, "element": "fire"},
        {"name": "Casey", "power": 96, "element": "fire"},
    ]
    spells = ["darkness", "tornado", "freeze", "meteor"]
    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    print(f"{sorted_artifacts[0]['name']} ({sorted_artifacts[0]['power']} "
          "power) comes before "
          f"{sorted_artifacts[1]['name']} ({sorted_artifacts[1]['power']} "
          "power)")
    print()
    print("Testing spell transformer...")
    print(spell_transformer(spells))
    print()
    print("Testing power filter...")
    print(power_filter(mages, 70))
    print()
    print("Testing mage stats...")
    print(mage_stats(mages))
