def cast_holy_strike(target):
    instant_damage = 30
    target["hp"]["apply_damage"](instant_damage)

def cast_heal(target):
    instant_heal = 50
    target["hp"]["apply_heal"](instant_heal)

paladin = {
        "is_player": True,
        "class": "Паладин",
        "maxhp": 130,
        "maxmp": 70,
        "score": 0, 
        "maxap": 3,
        "common_actions": {
            "attack_action_config": {"cost_ap": 0, "min_atk": 0, "max_atk": 0},
            "potions_configs": {"cost_ap": 0, "potions": []}
        },
        "active_abilities": [
            {"name": "Святой удар", "target": "single", "cost_ap": 1, "cost_mp": 20, "execute": cast_holy_strike},
            {"name": "Исцеление", "target": "self", "cost_ap": 1, "cost_mp": 30, "execute": cast_heal}
        ]
    }