import random

from objects_data import get_player_character_data, characters, get_enemies_data
from creature import create_creature
from input_output import choose_class, choose_name, show_player_info, show_final_results
from combat import fight
import game_data

def init_game():
    choice = choose_class(characters)
    name = choose_name()
    player_character_data = get_player_character_data(name, choice)
    game_data.player = create_creature(player_character_data)
    show_player_info(game_data.player)
    game_data.enemies.extend(get_enemies_data())

def game_cycle():
    global defeated
    
    i = 0
    print(f"\nВпереди {len(game_data.enemies)} врагов. Удачи!")
    while i < len(game_data.enemies) and game_data.player['hp']['current'] > 0:
        enemy = create_creature(game_data.enemies[i])
        extra = None

        if random.random() < 0.3 and i + 1 < len(game_data.enemies):
            extra = create_creature(game_data.enemies[i + 1])

        result = fight(game_data.player, enemy, extra)
        if result:
            game_data.defeated += 1
            if extra:
                game_data.defeated += 1
                i += 1
        i += 1

def show_statistic():
    show_final_results(game_data.player['name'], game_data.player['hp']['current'], game_data.defeated, game_data.player['score'])