from game_data import active_enemies
from statuses import add_stun_status, add_rage_status, increase_attack_damage


def cast_shield_strike(target):
    instant_damage = 25
    add_stun_status(target)
    target["hp"]["spend"](instant_damage)

def cast_rage(target):
    increase_attack_damage(target)
    add_rage_status(target)

warrior = {
        "is_player": True,
        "class": "Воин",
        "maxhp": 150,
        "maxmp": 40,
        "maxap": 3,
        "score": 0,
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 20, "max_atk": 35},
            "potions_configs": {"cost_ap": 1, "potions": [30, 30]}
        },
        "buff_atk": 0,
        "active_abilities": [
            {"name": "Щит-удар", "target": "single", "cost_mp": 10, "cost_ap": 1, "execute": cast_shield_strike},
            {"name": "Ярость", "target": "self",  "cost_mp": 20, "cost_ap": 1, "execute": cast_rage},
        ]
    }

