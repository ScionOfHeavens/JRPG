import input_output

def increase_attack_damage(target):
    target["min_attack"] *= 2
    target["max_attack"] *= 2
    
def decrease_attack_damage(target):
    target["min_attack"] //= 2
    target["max_attack"] //= 2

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
            "execute": lambda enemy: enemy["hp"]["apply_damage"](status["burn"]["damage"]) or input_output.burned_enemy(enemy["name"], status["burn"]["damage"], status["burn"]["turns"])
        },

        "rage": {
            "name": "rage",
            "turns": 3,
            "target": "self",
            "execute": lambda self: increase_attack_damage(self) if status["rage"]
        }
    }

    status = statuses[name]
    for param in config:
        status[param] = config[param]

    return status
