from copy import deepcopy
from hp import withHP
from mp import withMP
from ap import withAP
from common_actions import set_common_actions
from active_ability import withActiveAbilities
from passive_ability import withPassiveAbilities

creature_template = {
    "name": "", "class": "",
    "is_player": False,
    "maxhp": 0, "maxmp": 0, "maxap": 0,
    "common_actions": {
        "attack_action_config": {"cost_ap": 0, "min_atk": 0, "max_atk": 0},
        "potions_configs": {"cost_ap": 0, "potions": []}
    },
    "score": 0, "passive": None,
    "active_abilities": [], "passive_abilities": [], "statuses": []
}

def add_common_functions(entity):
    entity["can_continue_turn"] = lambda: entity["hp"]["is_alive"]() and not entity["ap"]["is_empty"]()

def create_creature(creature_data: dict):
    creature = deepcopy(creature_template)
    for property in creature_data:
        creature[property] = creature_data[property]
    
    withHP(creature, creature["maxhp"])
    withMP(creature, creature["maxmp"])
    withAP(creature, creature["maxap"])
    set_common_actions(creature, creature["common_actions"])
    withActiveAbilities(creature, creature["active_abilities"])
    withPassiveAbilities(creature, creature["passive_abilities"])
    add_common_functions(creature)
    return creature