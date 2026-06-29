from copy import deepcopy

from characters.heroes.warrior import warrior
from characters.heroes.wizard import wizard
from characters.heroes.archor import archor
from characters.heroes.paladin import paladin

characters = [
    warrior,
    wizard,
    archor,
    paladin
]

enemies_data = [
    {"name": "Слизь", "maxhp": 50,  "min_atk": 4,  "max_atk": 8, "maxap": 1, "potions": []},
    {"name": "Гоблин", "maxhp": 80,  "min_atk": 6,  "max_atk": 12, "maxap": 1, "potions": [20]},
    {"name": "Скелет", "maxhp": 100, "min_atk": 8,  "max_atk": 15, "maxap": 2, "potions": []},
    {"name": "Орк",  "maxhp": 130, "min_atk": 10, "max_atk": 18, "maxap": 2, "potions": [30]},
    {"name": "Вампир", "maxhp": 160, "min_atk": 15, "max_atk": 22, "maxap": 2, "potions": [40, 40]},
    {"name": "Тролль", "maxhp": 200, "min_atk": 14, "max_atk": 25, "maxap": 2, "potions": [50]},
    {"name": "Демон", "maxhp": 250, "min_atk": 18, "max_atk": 30, "maxap": 2, "potions": [60]},
    {"name": "Дракон",  "maxhp": 350, "min_atk": 22, "max_atk": 38, "maxap": 3, "potions": [100, 100]},
]

def get_enemies_data():
    return enemies_data

def get_player_character_data(name, index):
    char = deepcopy(characters[index])
    char["name"] = name
    char["is_player"] = True
    return char