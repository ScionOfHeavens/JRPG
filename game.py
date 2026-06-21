import random

from data import get_player_character_data, characters, get_enemies
from creature import create_creature
from input_output import choose_class, choose_name, show_player_info, show_final_results
from combat import fight
enemies = []
player = {}
defeated = 0

def init_game():
    choice = choose_class(characters)
    name = choose_name()
    player_character_data = get_player_character_data(name, choice)
    player.update(create_creature(player_character_data))
    show_player_info(player)
    enemies.extend(get_enemies())

def game_cycle():
    global defeated
    
    i = 0
    print(f"\nВпереди {len(enemies)} врагов. Удачи!")
    while i < len(enemies) and player['hp'] > 0:
        enemy = create_creature(enemies[i])
        extra = None

        if random.random() < 0.3 and i + 1 < len(enemies):
            extra = create_creature(enemies[i + 1])

        result = fight(player, enemy, extra)
        if result:
            defeated += 1
            if extra:
                defeated += 1
                i += 1
        i += 1

def show_statistic():
    show_final_results(player['name'], player['hp'], defeated, player['score'])