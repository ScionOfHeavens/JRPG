from game_data import active_enemies
from input_output import choose_target

def AddStatus(entity, status):
    status_template = {
        "name": "status",
        "turns": 0,
        "target": "no_one",
        "execute": lambda: None
    }

    for config in status_template:
        if config not in status:
            status[config] = status_template[config]

    get_target = {
        "single_enemy": lambda: active_enemies[choose_target(active_enemies)],
        "all_enemies": lambda: active_enemies,
        "self": lambda: entity,
        "no_one": lambda: None
    }[status["target"]]

    def lose_turn():
        status["turns"] -= 1
        if status["turns"] == 0:
            entity["statuses"].remove(status)
    
    def use_ability() -> None:
        lose_turn()
        target = get_target()
        status["execute"](target)

    status.update(
        {
            "use_ability": use_ability
        }
    )

    entity["statuses"].append(status)