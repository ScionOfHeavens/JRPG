from other import get_target_getter
from action import get_action

def withActiveAbility(entity, configs):
    # if "active_ability" not in configs:
    #     return get_action(entity, configs)
    
    execute = configs.pop("execute", lambda target: None)
    get_target = get_target_getter(entity, configs.pop("target", "no_one"))

    active_ability = {
        "name": configs.pop("name", "active_ability"),
        "cost_mp": configs.pop("cost_mp", 0),
        "condition": lambda: entity["mp"]["is_enough"](active_ability["cost_mp"]),
        "spend": lambda: entity["mp"]["spend"](active_ability["cost_mp"]),
        "execute": lambda: execute(get_target())
    }

    active_ability.update(configs)

    return get_action(entity, active_ability)

def withActiveAbilities(entity, configs):
    
    entity["actions"].extend([withActiveAbility(entity, config) for config in configs])
    