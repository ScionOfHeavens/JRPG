from statuses import add_burn_status

def cast_double_shot(target):
    instant_damage = 20
    target["hp"]["apply_damage"](instant_damage)

def cast_poison_arrow(target):
    instant_damage = 10
    target["hp"]["apply_damage"](instant_damage)
    add_burn_status(target, {"turns": 4, "damage": 8})

archor = {
        "class": "Лучник",
        "maxhp": 110,
        "maxmp": 60,
        "maxap": 4,
        "min_atk": 15, 
        "max_atk": 30,
        "potions": [30, 30],
        "score": 0,
        "active_abilities": [
            {"name": "Двойной выстрел", "target": "single_enemy", "cost_ap": 1, "cost_mp": 15, "execute": cast_double_shot},
            {"name": "Отравленная стрела", "target": "single_enemy", "cost_ap": 1, "cost_mp": 20, "execute": cast_poison_arrow},
        ]
}