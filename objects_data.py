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
    {"name": "Слизь", "maxhp": 50, "maxap": 1, 
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 4, "max_atk": 8},
            "potions_configs": {"cost_ap": 1, "potions": []}
        }
    },
    {"name": "Гоблин", "maxhp": 80, "maxap": 1,  
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 6, "max_atk": 12},
            "potions_configs": {"cost_ap": 1, "potions": [15]}
        }
    },
    {"name": "Скелет", "maxhp": 100, "min_atk": 8, 
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 8, "max_atk": 15},
            "potions_configs": {"cost_ap": 1, "potions": []}
        }
    },
    {"name": "Орк",  "maxhp": 130, "maxap": 2, 
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 4, "max_atk": 8},
            "potions_configs": {"cost_ap": 1, "potions": [30]}
        }
    },
    {"name": "Вампир", "maxhp": 160, "min_atk": 15, "max_atk": 22, "maxap": 2, "potions": [40, 40], 
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 4, "max_atk": 8},
            "potions_configs": {"cost_ap": 1, "potions": []}
        }
    },
    {"name": "Тролль", "maxhp": 200, "min_atk": 14, "max_atk": 25, "maxap": 2, "potions": [50], 
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 4, "max_atk": 8},
            "potions_configs": {"cost_ap": 1, "potions": []}
        }
    },
    {"name": "Демон", "maxhp": 250, "min_atk": 18, "max_atk": 30, "maxap": 2, "potions": [60], 
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 4, "max_atk": 8},
            "potions_configs": {"cost_ap": 1, "potions": []}
        }
    },
    {"name": "Дракон",  "maxhp": 350, "min_atk": 22, "max_atk": 38, "maxap": 3, "potions": [100, 100], 
        "common_actions": {
            "attack_action_config": {"cost_ap": 1, "min_atk": 4, "max_atk": 8},
            "potions_configs": {"cost_ap": 1, "potions": []}
        }
    },
]

def get_enemies_data():
    return enemies_data

def get_player_character_data(name, index):
    char = deepcopy(characters[index])
    char["name"] = name
    char["is_player"] = True
    return char