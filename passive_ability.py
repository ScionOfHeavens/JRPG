

from game_data import active_enemies
from input_output import choose_target

def withPassiveAbility(entity, data):
    passive_ability = {
        "name": "passive_ability",
        "event": "every_turn",
        "target": "no_one",
        "execute": lambda: None
    }

    for config in data:
        passive_ability[config] = data[config]

    get_target = {
        "single_enemy": lambda: active_enemies[choose_target(active_enemies)],
        "all_enemies": lambda: active_enemies,
        "self": lambda: entity,
        "no_one": lambda: None
    }[passive_ability["target"]]
    
    def use_ability() -> None:
        target = get_target()
        passive_ability["execute"](target)

    passive_ability.update(
        {
            "get_target":  get_target[passive_ability["target"]],
            "use_ability": use_ability
        }
    )

    return passive_ability

        

def withPassiveAbilities(entity, data):
    entity["passive_abilities"] = [withPassiveAbility(entity, dat) for dat in data]
    
