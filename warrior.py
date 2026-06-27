from game_data import active_enemies
from statuses import get_status

def add_stun_status(target):
    target["statuses"].append(get_status("stun"))

def shield_hit(target):
    instant_damage = 25
    add_stun_status(target)
    target["hp"]["apply_damage"](instant_damage)

def add_rage(target):


warrior = {
        "name": "",
        "class": "Воин",
        "maxhp": 150,
        "maxmp": 40,
        "min_atk": 20, "max_atk": 35,
        "potions": [30, 30],
        "score": 0,
        "maxap": 3,
        "passive": {"type": "lifesteal", "value": 0.2},
        "buff_atk": 0,
        "active_abilities": [
            {"name": "Щит-удар", "target": "single_enemy", "cost_mp": 10, "cost_ap": 1, "execute": shield_hit},
            {"name": "Ярость", "target": "self",  "cost_mp": 20, "cost_ap": 1, "execute": add_rage},
        ]
    }

