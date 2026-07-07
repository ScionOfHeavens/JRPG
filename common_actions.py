from random import randint
from other import get_target_getter
from action import get_action

def get_attack_action(entity, configs):
    get_single_enemy = get_target_getter(entity, "single")
    attack_action =  get_action(entity, {
        "name": "attack",
        "is_common": True,
        "cost_ap": configs["cost_ap"],
        "min_atk": configs["min_atk"],
        "max_atk": configs["max_atk"],
        "execute": lambda: get_single_enemy()["hp"]["spend"](randint(attack_action["min_atk"], attack_action["max_atk"]))
    })
    return attack_action

def get_strong_attack_action(entity, configs):
    strong_attack_action = get_attack_action(entity, configs)
    strong_attack_action["name"] = "strong_attack"
    strong_attack_action["cost_ap"] *= 2
    strong_attack_action["min_atk"] *= 2
    strong_attack_action["max_atk"] *= 2
    return strong_attack_action

def use_potion(entity, configs):
    get_self = get_target_getter(entity, "self")
    potion_action =  get_action(entity, {
        "name": "use_potion",
        "is_common": True,
        "cost_ap": configs["cost_ap"],
        "potions": configs["potions"], 
        "execute": lambda: get_self()["hp"]["restore"](potion_action["potions"].pop()) if len(potion_action["potions"]) > 0 else None
    })
    return potion_action

def end_turn(entity):
    potion_action =  get_action(entity, {
        "name": "end turn",
        "is_common": True,
        "execute": lambda: entity["ap"]["empty"]()
    })
    return potion_action

def set_common_actions(entity, configs):
    entity["actions"] = [
            get_attack_action(entity, configs["attack_action_config"]), 
            get_strong_attack_action(entity, configs["attack_action_config"]),
            use_potion(entity, configs["potions_configs"]),
            end_turn(entity)
        ]