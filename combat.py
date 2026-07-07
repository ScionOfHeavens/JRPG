import random
import input_output
import game_data
from action import get_from_ability

def start_statuses_turn(creature):
    for status in creature["statuses"]:
        status["use_ability"]()

def start_turn(entity):
    if entity["is_player"]:
        input_output.start_turn(entity)
    entity['ap']['restore_full']()
    turn_restored_mana = 10
    entity['mp']['restore'](turn_restored_mana)
    start_statuses_turn(entity)

def can_continue_fight(player, active_enemies):
    return player['hp']['is_alive']() and active_enemies

def fight(player, enemy, extra_enemy=None):
    active_enemies = game_data.active_enemies
    active_enemies.extend([enemy] + ([extra_enemy] if extra_enemy else []))

    input_output.start_fight(enemy, extra_enemy)

    entities = [player] + active_enemies
    while can_continue_fight(player, active_enemies):
        for entity in entities.copy():
            start_turn(entity)

            while entity["can_continue_turn"]() and can_continue_fight(player, active_enemies):
                enabled_actions = list(filter(lambda action: action["condition"](),entity["actions"]))
                choice = input_output.choose_action(entity["is_player"], enabled_actions)
                enabled_actions[choice]["execute"]()

    if not active_enemies:
        reward = random.randint(20, 50)
        if extra_enemy:
            reward = int(reward * 1.5)
        player['score'] += reward
        input_output.fight_victory_call(reward)
        if random.random() < 0.5:
            get_from_ability(player, "use_potion", "potions").append(random.randint(20, 40))
            input_output.potion_found()
        return True
    return False