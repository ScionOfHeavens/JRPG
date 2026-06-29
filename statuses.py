import input_output
import status

def increase_attack_damage(target):
    target["min_atk"] *= 2
    target["max_atk"] *= 2
    
def decrease_attack_damage(target):
    target["min_atk"] //= 2
    target["max_atk"] //= 2

def get_status(name, config = []):
    statuses = {
        "stun": {
            "name": "stun",
            "turns": 1,
            "target": "single_enemy",
            "execute": lambda enemy: enemy["ap"]["empty"]() or input_output.show_enemy_stun_status(enemy["name"])
        },

        "burn": {
            "name": "burn",
            "turns": 3,
            "damage": 10,
            "target": "single_enemy",
            "execute": lambda enemy: enemy["hp"]["apply_damage"](status["damage"]) or input_output.burned_enemy(enemy["name"], status["damage"], status["turns"])
        },

        "rage": {
            "name": "rage",
            "turns": 3,
            "target": "self",
            "execute": lambda self: decrease_attack_damage(self) if status["turns"] == 1 else None
        }
    }

    status = statuses[name]
    for param in config:
        status[param] = config[param]

    return status

def add_stun_status(target, config = []):
    status.AddStatus(target, get_status("stun", config))

def add_rage_status(target, config = []):
    status.AddStatus(target, get_status("rage", config))

def add_burn_status(target, config = []):
    status.AddStatus(target, get_status("burn", config))