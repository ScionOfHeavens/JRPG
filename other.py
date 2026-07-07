from input_output import choose_target
import game_data

def get_target_getter(entity, str_target):
    return {
        "single": lambda: game_data.active_enemies[choose_target(game_data.active_enemies)],
        "all": lambda: game_data.active_enemies,
        "self": lambda: entity,
        "no_one": lambda: None
    }[str_target] if entity.get("is_player", False) else lambda: game_data.player