from copy import deepcopy
characters = [
    {
        "name": "",
        "class": "Воин",
        "hp": 150, "maxhp": 150,
        "mana": 40, "maxmana": 40,
        "min_atk": 20, "max_atk": 35,
        "potions": [30, 30],
        "score": 0, "ap": 3, "max_ap": 3,
        "passive": {"type": "lifesteal", "value": 0.2},
        "buff_atk": 0,
        "abilities": [
            {"name": "Щит-удар", "cost": 10, "type": "stun", "damage": 25},
            {"name": "Ярость",   "cost": 20, "type": "buff",  "damage": 0},
        ]
    },
    {
        "name": "",
        "class": "Маг",
        "hp": 80, "maxhp": 80,
        "mana": 100, "maxmana": 100,
        "min_atk": 10, "max_atk": 20,
        "potions": [30],
        "score": 0, "ap": 3, "max_ap": 3,
        "abilities": [
            {"name": "Фаербол",         "cost": 25, "type": "burn",  "damage": 35, "dot": 10, "dot_turns": 3},
            {"name": "Ледяной осколок", "cost": 20, "type": "stun",  "damage": 15}
        ]
    },
    {
        "name": "",
        "class": "Лучник",
        "hp": 110, "maxhp": 110,
        "mana": 60, "maxmana": 60,
        "min_atk": 15, "max_atk": 30,
        "potions": [30, 30],
        "score": 0, "ap": 4, "max_ap": 4,
        "abilities": [
            {"name": "Двойной выстрел",    "cost": 15, "type": "double", "damage": 20},
            {"name": "Отравленная стрела", "cost": 20, "type": "burn",   "damage": 10, "dot": 8, "dot_turns": 4},
        ]
    },
    {
        "name": "",
        "class": "Паладин",
        "hp": 130, "maxhp": 130,
        "mana": 70, "maxmana": 70,
        "min_atk": 15, "max_atk": 25,
        "potions": [40, 40, 40],
        "score": 0, "ap": 3, "max_ap": 3,
        "abilities": [
            {"name": "Святой удар", "cost": 20, "type": "stun", "damage": 30},
            {"name": "Исцеление",   "cost": 30, "type": "heal", "damage": 0, "heal": 50},
        ]
    },
]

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

def get_player_character_data(name, index):
    char = deepcopy(characters[index])
    char["name"] = name
    char["is_player"] = True
    return char