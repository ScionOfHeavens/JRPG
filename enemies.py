enemies_pool = [
    {"name": "Слизь",   "hp": 50,  "maxhp": 50,  "min_atk": 4,  "max_atk": 8,  "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 1, "max_ap": 1, "potions": []},
    {"name": "Гоблин",  "hp": 80,  "maxhp": 80,  "min_atk": 6,  "max_atk": 12, "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 1, "max_ap": 1, "potions": [20]},
    {"name": "Скелет",  "hp": 100, "maxhp": 100, "min_atk": 8,  "max_atk": 15, "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 2, "max_ap": 2, "potions": []},
    {"name": "Орк",     "hp": 130, "maxhp": 130, "min_atk": 10, "max_atk": 18, "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 2, "max_ap": 2, "potions": [30]},
    {"name": "Вампир",  "hp": 160, "maxhp": 160, "min_atk": 15, "max_atk": 22, "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 2, "max_ap": 2, "potions": [40, 40]},
    {"name": "Тролль",  "hp": 200, "maxhp": 200, "min_atk": 14, "max_atk": 25, "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 2, "max_ap": 2, "potions": [50]},
    {"name": "Демон",   "hp": 250, "maxhp": 250, "min_atk": 18, "max_atk": 30, "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 2, "max_ap": 2, "potions": [60]},
    {"name": "Дракон",  "hp": 350, "maxhp": 350, "min_atk": 22, "max_atk": 38, "stunned": False, "burn_damage": 0, "burn_turns": 0, "ap": 3, "max_ap": 3, "potions": [100, 100]},
]

def get_enemies():
    return [
        {**e, "stunned": False, "burn_damage": 0, "burn_turns": 0, "potions": list(e["potions"])}
        for e in enemies_pool
    ]