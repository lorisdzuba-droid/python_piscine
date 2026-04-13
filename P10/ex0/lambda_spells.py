
def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    filt = []
    gen = filter(lambda x: x['power'] >= min_power, mages)
    for i in gen:
        filt.append(i)
    return filt


def spell_transformer(spells: list[str]) -> list[str]:
    trans = []
    gen = map(lambda x: "* " + x + " *", spells)
    for i in gen:
        trans.append(i)
    return trans


def mage_stats(mages: list[dict]) -> dict:
    stat = {'max_power': None, 'min_power': None, 'avg_power': 0.0}
    stat['max_power'] = max(mages, key=lambda x: x['power'])['power']
    stat['min_power'] = min(mages, key=lambda x: x['power'])['power']
    raw_avg = sum(map(lambda x: x['power'], mages)) / len(mages)
    stat['avg_power'] = float(f"{raw_avg:.2f}")
    return stat


arti = [{'name': "1", 'power': 12},
        # {'name': "12", 'power': 1},
        {'name': "13", 'power': 16},
        {'name': "14", 'power': 12}]
mages = [{'name': "1", 'power': 12, 'element': "water"},
         {'name': "12", 'power': 1, 'element': "water"},
         {'name': "13", 'power': 16, 'element': "water"},
         {'name': "14", 'power': 12, 'element': "water"}]
print("Testing artifact sorter...")
print(artifact_sorter(arti))
print("\nTesting mage filter")
print(power_filter(mages, 2))
print("\nTesting spell transformation")
print(spell_transformer(["hello", "world", "hihi"]))
print("\nTesting mage stats")
print(mage_stats(mages))
