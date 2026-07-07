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
        "is_player": True,
        "class": "Маг",
        "maxhp": 80,
        "maxmp": 100,
        "maxap": 3,
        "common_actions": {
            "attack_action_config": {"cost_ap": 0, "min_atk": 0, "max_atk": 0},
            "potions_configs": {"cost_ap": 0, "potions": []}
        },
        "score": 0, 
        "active_abilities": [
            {"name": "Фаербол", "target": "single", "cost_ap": 1, "cost_mp": 25, "execute": cast_fireball},
            {"name": "Ледяной осколок", "target": "single", "cost_ap": 1, "cost_mp": 20, "execute": cast_ice_pick}
        ]
    }