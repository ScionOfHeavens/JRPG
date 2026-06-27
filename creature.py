from copy import deepcopy
from hp import withHP
from mp import withMP
from ap import withAP
from active_ability import withActiveAbilities
from passive_ability import withPassiveAbilities

creature_template = {
    "name": "",
    "class": "",
    "maxhp": 0,
    "maxmana": 0,
    "min_atk": 0, "max_atk": 0,
    "potions": [],
    "score": 0,
    "max_ap": 0,
    "passive": None,
    "buff_atk": 0,
    "active_abilities": [],
    "passive_abilities": [],
    "statuses": []
}

def create_creature(creature_data: dict):
    creature = deepcopy(creature_template)
    for property in creature_data:
        creature[property] = creature_data[property]
    withHP(creature, creature["maxhp"])
    withMP(creature, creature["maxmana"])
    withAP(creature, creature["max_ap"])
    withActiveAbilities(creature, creature["active_abilities"])
    withPassiveAbilities(creature, creature["passive_abilities"])
    return creature