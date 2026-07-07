from statuses import add_burn_status

def cast_double_shot(target):
    instant_damage = 20
    target["hp"]["apply_damage"](instant_damage)

def cast_poison_arrow(target):
    instant_damage = 10
    target["hp"]["apply_damage"](instant_damage)
    add_burn_status(target, {"turns": 4, "damage": 8})

archor = {
        "is_player": True,
        "class": "Лучник",
        "maxhp": 110,
        "maxmp": 60,
        "maxap": 4,
        "common_actions": {
            "attack_action_config": {"cost_ap": 0, "min_atk": 0, "max_atk": 0},
            "potions_configs": {"cost_ap": 0, "potions": []}
        },
        "score": 0,
        "active_abilities": [
            {"name": "Двойной выстрел", "target": "single", "cost_ap": 1, "cost_mp": 15, "execute": cast_double_shot},
            {"name": "Отравленная стрела", "target": "single", "cost_ap": 1, "cost_mp": 20, "execute": cast_poison_arrow},
        ]
}