from game_data import active_enemies
from input_output import choose_target

def withActiveAbility(entity, active_ability):
    active_ability_template = {
        "name": "active_ability",
        "cost_ap": 0,
        "cost_mp": 0,
        "target": "no_one",
        "execute": lambda: None
    }
    for config in active_ability_template:
        if config not in active_ability:
            active_ability[config] = active_ability_template[config]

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
        if not can_use_ability():
            return
        entity["ap"]["spend"](active_ability["cost_ap"])
        entity["mp"]["spend"](active_ability["cost_mp"])
        target = get_target()
        active_ability["execute"](target)

    active_ability.update(
        {
            "use_ability": use_ability
        }
    )

    return active_ability

        

def withActiveAbilities(entity, data):
    entity["active_abilities"] = [withActiveAbility(entity, dat) for dat in data]
    
