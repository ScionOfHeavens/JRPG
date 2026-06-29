def cast_holy_strike(target):
    instant_damage = 30
    target["hp"]["apply_damage"](instant_damage)

def cast_heal(target):
    instant_heal = 50
    target["hp"]["apply_heal"](instant_heal)

paladin = {
        "class": "Паладин",
        "maxhp": 130,
        "maxmp": 70,
        "min_atk": 15, "max_atk": 25,
        "potions": [40, 40, 40],
        "score": 0, 
        "maxap": 3,
        "active_abilities": [
            {"name": "Святой удар", "target": "single_enemy", "cost_ap": 1, "cost_mp": 20, "execute": cast_holy_strike},
            {"name": "Исцеление", "target": "self", "cost_ap": 1, "cost_mp": 30, "execute": cast_heal}
        ]
    }