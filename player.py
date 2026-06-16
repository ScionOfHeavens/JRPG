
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
            {"name": "Ледяной осколок", "cost": 20, "type": "stun",  "damage": 15},
            {}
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

def create_player(name, index):
    char = characters[index]
    return {
        **char,
        "name": name,
        "potions": list(char["potions"])
    }