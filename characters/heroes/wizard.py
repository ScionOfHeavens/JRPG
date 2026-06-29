from statuses import add_stun_status, add_burn_status

def cast_fireball(target):
    instant_damage = 35
    target["hp"]["apply_damage"](instant_damage)
    add_burn_status(target)

def cast_ice_pick(target):
    instant_damage = 15
    target["hp"]["apply_damage"](instant_damage)
    add_stun_status(target)

wizard = {
        "class": "Маг",
        "maxhp": 80,
        "maxmp": 100,
        "min_atk": 10, 
        "max_atk": 20,
        "potions": [30],
        "score": 0, 
        "maxap": 3,
        "active_abilities": [
            {"name": "Фаербол", "target": "single_enemy", "cost_ap": 1, "cost_mp": 25, "execute": cast_fireball},
            {"name": "Ледяной осколок", "target": "single_enemy", "cost_ap": 1, "cost_mp": 20, "execute": cast_ice_pick}
        ]
    }