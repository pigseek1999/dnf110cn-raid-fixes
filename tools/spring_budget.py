"""Offline planning only. No game files, credentials or network required."""
from math import ceil
from random import Random
from statistics import mean


def recipe_units(rng, slots, weapon, first, second):
    """A weapon consumes two units per attempt. The third try always succeeds."""
    units = 0
    for slot in range(slots):
        attempts = 1
        if rng.random() >= first:
            attempts += 1 + int(rng.random() >= second)
        units += attempts * (2 if weapon and slot == 0 else 1)
    return units


def route(rng):
    pools = [{0}, set(range(1, 6)), {6, 7, 8}, {9, 10}]
    runs = souls = 0
    found = set()
    while souls < 1 + 3 * (11 - len(found)):
        runs += 1
        if rng.random() >= 0.12:
            continue
        pool = max(pools, key=lambda p: len(p - found) / len(p))
        slot = rng.choice(sorted(pool)) if rng.random() < 0.70 else rng.randrange(11)
        if slot in found:
            souls += 1
        found.add(slot)

    timewar = recipe_units(rng, 6, False, .75, .95)
    sky = recipe_units(rng, 12, True, .70, .90)
    vortex = recipe_units(rng, 5, False, .65, .85)
    prey = recipe_units(rng, 7, True, .65, .85)
    energy = max(0, ceil((runs - 10) / 3), ceil((260 - 2 * runs) / 8))
    white = energy + 52 + 4 * (timewar + sky + vortex + prey)
    # attempts, minutes, gold in units of 10,000
    rows = [(runs, 1.5, 1.5), (white, 2, 5), (1, 8, 24), (1, 12, 32),
            (48, 3, 8), (48, 4, 10), (2 * timewar, 8, 16), (2 * sky, 6, 15),
            (ceil(2.5 * vortex), 12, 26), (ceil(2.5 * prey), 16, 34), (24, 9, 18)]
    hours = sum(n * minutes for n, minutes, _ in rows) * 1.2 / 60
    gold = sum(n * amount for n, _, amount in rows)
    return (runs, energy, white, *(row[0] for row in rows[6:10]), hours, gold)


def spend(rng, stages):
    gold = materials = 0
    for chance, cost, amount in stages:
        while True:
            gold += cost
            materials += amount
            if rng.random() < chance:
                break
    return gold, materials


def budget(rng, income):
    reinforce = [(1, 5, 20)] * 7 + [(.90, 10, 30), (.80, 15, 40), (.65, 25, 60),
                                    (.45, 55, 100), (.30, 100, 150)]
    amplify = [(1, 2, 1)] * 5 + [(.90, 4, 2), (.80, 6, 2), (.70, 10, 3),
                                 (.55, 18, 4), (.40, 30, 5)]
    weapon, cubes = spend(rng, reinforce)
    armor, crystals = spend(rng, amplify * 11)
    balance = income * .92 - 440 - 720 - 408 - weapon - armor
    return balance, cubes, crystals, int(balance < 0)


def main():
    rng, costs = Random(95), Random(20261227)
    rows = []
    for _ in range(20000):
        result = route(rng)
        rows.append(result + budget(costs, result[-1]))
    labels = ("abyss energy white timewar sky vortex prey hours income balance "
              "cubes crystals gold_shortfall").split()
    for key, column in zip(labels, zip(*rows)):
        values = sorted(column)
        print(key, round(mean(values), 4), [round(values[i], 2) for i in (999, 9999, 18999)])


if __name__ == "__main__":
    main()
