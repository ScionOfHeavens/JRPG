def show_stats(player, active_enemies):
    print(f"\n{player['name']} [{player['class']}] | HP: {player['hp']['current']}/{player['hp']['max']} | Мана: {player['mp']['current']}/{player['mp']['max']} | Зелья: {len(player['potions'])} | ОД: {player['ap']['current']}/{player['ap']['max']}")
    for i, e in enumerate(active_enemies):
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
        atk = f"{character['min_atk']}-{character['max_atk']}"
        potions = len(character['potions'])

        print(f"{i+1} - {classname} | HP: {maxhp} | Мана: {maxmana} | Атака: {atk} | Зелья: {potions} | ОД: {max_ap}")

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
    for ab in player['active_abilities']:
        print(f"  - {ab['name']} (очков действия: {ab['cost_ap']}, мана: {ab['cost_mp']})")

def start_player_turn(player_ap):
    print(f"\n--- Ваш ход! ({player_ap} ОД) ---")

def show_warrning_not_enougth_mana():
    print("  Недостаточно ОД!")

def wrong_choice():
    print("  Неверный выбор!")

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

def choose_action():
    print("1 - Атаковать        (1 ОД)")
    print("2 - Сильный удар     (2 ОД)")
    print("3 - Способность      (1 ОД)")
    print("4 - Использовать зелье (1 ОД)")
    print("5 - Пропустить ход")
    return input("Ваш выбор: ")
    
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


def choose_ability(abilities):
    print("\nСпособности:")
    for i, ab in enumerate(abilities):
        print(f"  {i+1}. {ab['name']} (мана: {ab['cost_mp']}, очков_действия мана: {ab['cost_ap']})")
    while True:
        try:
            choice = int(input("Выберите способность: ")) - 1
            if 0 <= choice < len(abilities):
                return choice
            print(f"  Введите число от 1 до {len(abilities)}!")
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