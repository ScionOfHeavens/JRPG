from player import create_player, characters
from enemies import get_enemies
from combat import fight
from input_output import choose_class, choose_name, show_player_info, show_final_results
import random

choice = choose_class(characters)
name = choose_name()
player = create_player(name, choice)
show_player_info(player)

enemies = get_enemies()
print(f"\nВпереди {len(enemies)} врагов. Удачи!")

defeated = 0
i = 0

while i < len(enemies) and player['hp'] > 0:
    enemy = enemies[i]
    extra = None

    if random.random() < 0.3 and i + 1 < len(enemies):
        extra = enemies[i + 1]

    result = fight(player, enemy, extra)
    if result:
        defeated += 1
        if extra:
            defeated += 1
            i += 1
    i += 1

show_final_results(player['name'], player['hp'], defeated, player['score'])