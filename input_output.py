from random import randint
from action import get_from_ability
import game_data

def got_damage(entity, dmg):
    print(f"{entity["name"]} получил {dmg} урона")

def show_stats():
    player = game_data.player
    print(f"\n{player['name']} [{player['class']}] | HP: {player['hp']['current']}/{player['hp']['max']} | Мана: {player['mp']['current']}/{player['mp']['max']} | Зелья: {len(get_from_ability(player, "use_potion", "potions"))} | ОД: {player['ap']['current']}/{player['ap']['max']}")
    for i, e in enumerate(game_data.active_enemies):
        status_str = ""
        for status in e["statuses"]:
            status_str = status["name"]
        print(f"  {i+1}. {e['name']} | HP: {e['hp']['current']}/{e['hp']['max']}{status_str}")
    print("-" * 40)

def show_characters(characters):
    for i, character in enumerate(characters):
        classname = character['class']
        maxhp = character['maxhp']
        maxmana = character['maxmp']
        max_ap = character['maxap']
        min_atk = character["common_actions"]["attack_action_config"]['min_atk']
        max_atk = character["common_actions"]["attack_action_config"]['max_atk']
        potions = character["common_actions"]["potions_configs"]['potions']
        atk = f"{min_atk}-{max_atk}"
        potions_amount = len(potions)

        print(f"{i+1} - {classname} | HP: {maxhp} | Мана: {maxmana} | Атака: {atk} | Зелья: {potions_amount} | ОД: {max_ap}")

def greeting():
    print("=" * 40)
    print("     ДОБРО ПОЖАЛОВАТЬ В RPG!")
    print("=" * 40)

def choose_class(characters):
    print("\nВыберите класс:")
    show_characters(characters)

    while True:
        try:
            choice = int(input("\nВаш выбор: ")) - 1
            if 0 <= choice < len(characters):
                return choice
            else:
                print(f"  Введите число от 1 до {len(characters)}!")
        except Exception:
            print("  Введите число!")

def choose_name():
    while True:
        name = input("Введите имя персонажа: ").strip()
        if name:
            return name
        print("  Имя не может быть пустым!")

def show_player_info(player):
    print(f"\nВы выбрали: {player['class']} - {player['name']}")
    print("Способности:")
    for ab in filter(lambda action: not action.get("is_common", False),player['actions']):
        mana_cost = f", мана: {ab['cost_mp']}" if "cost_mp" in ab else ""
        print(f"  - {ab['name']} (очков действия: {ab['cost_ap']}{mana_cost})")

def start_fight(enemy, extra_enemy):
    print(f"\n{'=' * 40}")
    if extra_enemy:
        print(f"  ВНИМАНИЕ! Сразу два врага: {enemy['name']} и {extra_enemy['name']}!")
    else:
        print(f"  Встреча с врагом: {enemy['name']}!")
    print(f"{'=' * 40}")

def start_turn(entity):
    if entity["is_player"]:
        start_player_turn()
    else:
        start_enemy_turn(entity["name"])


def start_player_turn():
    show_stats()
    print(f"\n--- Ваш ход! ({game_data.player["ap"]["current"]} ОД) ---")

def show_warrning_not_enougth_mana():
    print("  Недостаточно ОД!")

def wrong_choice():
    print("  Неверный выбор!")

def start_enemy_turn(enemy_name):
    print(f"\n--- Ход  {enemy_name}---")

def start_enemies_turn():
    print(f"\n--- Ход врагов ---")

def show_enemy_stun_status(name):
    print(f"  {name} оглушён и пропускает ход!")

def enemy_make_strong_attack(name):
    print(f"  {name} наносит СИЛЬНЫЙ УДАР!")

def enemy_make_weak_attack(name):
    print(f"  {name} наносит удар")

def enemy_heals(name, heal, hp, maxhp):
    print(f"  {name} выпивает зелье и лечит {heal} HP! (HP: {hp}/{maxhp})")

def potion_found():
    print("  Вы нашли зелье!")

def enemy_defeated(name):
    print(f"  {name} побеждён!")

def fight_victory_call(reward):
    print(f"\n  Победа! +{reward} очков!")

def burned_enemy(name, damage, turns):
    print(f"  {name} горит! -{damage} HP. Осталось ходов: {turns}")

def choose_action(is_player, enabled_actions):
    if is_player:
        return player_choose_action(enabled_actions)
    else:
        return randint(0, len(enabled_actions) - 1)

def player_choose_action(enabled_actions):
    while True:
        for i, action in enumerate(enabled_actions):
            mana_cost = f", {action["cost_mp"]}  MP" if "cost_mp" in action else ""
            print(f"{i}. {action["name"]} ({action["cost_ap"]} ОД{mana_cost})")
        choice = int(input("Ваш выбор: "))
        if choice in range(len(enabled_actions)):
            return choice
        wrong_choice()

    
def choose_target(active_enemies):
    if len(active_enemies) == 1:
        return 0
    for i, e in enumerate(active_enemies):
        print(f"  {i+1}. {e['name']} (HP: {e['hp']['current']}/{e['hp']['max']})")
    while True:
        try:
            t = int(input(f"Выберите цель (1-{len(active_enemies)}): ")) - 1
            if 0 <= t < len(active_enemies):
                return t
            print(f"  Введите число от 1 до {len(active_enemies)}!")
        except ValueError:
            print("  Введите число!")

def show_final_results(name, player_hp, defeated, score):
    print(f"\n{'=' * 40}")
    if player_hp <= 0:
        print(f"  {name} погиб в бою...")
    else:
        print(f"  {name} победил всех врагов!")
    print(f"  Побеждено врагов: {defeated}")
    print(f"  Финальные очки: {score}")
    print(f"{'=' * 40}")