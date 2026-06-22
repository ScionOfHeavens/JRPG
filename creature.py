from copy import deepcopy
from hp import withHP
from mp import withMP

creature_template = {
    "name": "",
    "class": "",
    "hp": 0, "maxhp": 0,
    "mp": 0, "maxmp": 0,
    "min_atk": 0, "max_atk": 0,
    "potions": [],
    "score": 0, "ap": 0, "max_ap": 0,
    "passive": None,
    "buff_atk": 0,
    "abilities": []
}

def create_creature(creature_data: dict):
    creature = deepcopy(creature_template)
    for property in creature_data:
        creature[property] = creature_data[property]
    creature = withHP(creature, creature["maxhp"])
    creature = withMP(creature, creature["maxmana"])
    return creature