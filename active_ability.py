from game_data import active_enemies
from input_output import choose_target

def withActiveAbility(entity, data):
    active_ability = {
        "name": "active_ability",
        "cost_ap": 0,
        "cost_mp": 0,
        "target": "no_one",
        "execute": lambda: None
    }
    for config in data:
        active_ability[config] = data[config]

    get_target = {
        "single_enemy": lambda: active_enemies[choose_target(active_enemies)],
        "all_enemies": lambda: active_enemies,
        "self": lambda: entity,
        "no_one": lambda: None
    }[active_ability["target"]]

    def can_use_ability() -> bool:
        if not entity["ap"]["is_enough"](active_ability["cost_ap"]):
            return False
        if not entity["mp"]["is_enough"](active_ability["cost_mp"]):
            return False
        return True
    
    def use_ability() -> None:
        entity["ap"]["spend"](active_ability["cost_ap"])
        entity["mp"]["spend"](active_ability["cost_mp"])
        target = get_target()
        active_ability["execute"](target)

    active_ability.update(
        {
            "can_use_ability": can_use_ability,
            "use_ability": use_ability
        }
    )

    return active_ability

        

def withActiveAbilities(entity, data):
    entity["active_abilities"] = [withActiveAbility(entity, dat) for dat in data]
    
