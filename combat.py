import random
import input_output

def show_stats(player, active_enemies):
    print(f"\n{player['name']} [{player['class']}] | HP: {player['hp']}/{player['maxhp']} | Мана: {player['mana']}/{player['maxmana']} | Зелья: {len(player['potions'])} | ОД: {player['ap']}/{player['max_ap']}")
    for i, e in enumerate(active_enemies):
        status = ""
        if e["stunned"]:
            status += " [СТАНОК]"
        if e["burn_turns"] > 0:
            status += f" [ГОРИТ {e['burn_turns']} ход.]"
        print(f"  {i+1}. {e['name']} | HP: {e['hp']}/{e['maxhp']}{status}")
    print("-" * 40)

def attack(attacker, defender):
    damage = random.randint(attacker['min_atk'], attacker['max_atk'])
    crit = random.random() < 0.2
    if crit:
        damage *= 2
        print(f"  КРИТ! {attacker['name']} наносит {damage} урона!")
    else:
        print(f"  {attacker['name']} наносит {damage} урона.")
    defender['hp'] = max(0, defender['hp'] - damage)

def use_ability(player, active_enemies):
    choice = input_output.choose_ability(player['abilities'])
    ab = player['abilities'][choice]

    if player['mana'] < ab['cost']:
        print("  Недостаточно маны!")
        return False

    t = input_output.choose_target(active_enemies)
    target = active_enemies[t]
    player['mana'] -= ab['cost']

    if ab['type'] == "burn":
        target['hp'] = max(0, target['hp'] - ab['damage'])
        target['burn_damage'] = ab['dot']
        target['burn_turns'] = ab['dot_turns']
        print(f"  {ab['name']}! {target['name']} получает {ab['damage']} урона и загорается!")

    elif ab['type'] == "stun":
        target['hp'] = max(0, target['hp'] - ab['damage'])
        target['stunned'] = True
        print(f"  {ab['name']}! {target['name']} получает {ab['damage']} урона и оглушён!")

    elif ab['type'] == "double":
        target['hp'] = max(0, target['hp'] - ab['damage'] * 2)
        print(f"  {ab['name']}! {target['name']} получает {ab['damage'] * 2} урона!")

    elif ab['type'] == "buff":
        player['min_atk'] = int(player['min_atk'] * 1.5)
        player['max_atk'] = int(player['max_atk'] * 1.5)
        print(f"  {ab['name']}! Ваша атака усилена на этот бой!")

    elif ab['type'] == "heal":
        player['hp'] = min(player['maxhp'], player['hp'] + ab['heal'])
        print(f"  {ab['name']}! Вы восстановили {ab['heal']} HP. HP: {player['hp']}/{player['maxhp']}")

    return True

def use_potion(player):
    if not player['potions']:
        print("  Зелий нет!")
        return False
    heal = player['potions'].pop(0)
    player['hp'] = min(player['maxhp'], player['hp'] + heal)
    print(f"  Вы выпили зелье и восстановили {heal} HP. HP: {player['hp']}/{player['maxhp']}")
    return True

def process_burn(active_enemies):
    for e in active_enemies:
        if e['burn_turns'] > 0:
            e['hp'] = max(0, e['hp'] - e['burn_damage'])
            e['burn_turns'] -= 1
            print(f"  {e['name']} горит! -{e['burn_damage']} HP. Осталось ходов: {e['burn_turns']}")

def fight(player, enemy, extra_enemy=None):
    active_enemies = [enemy] + ([extra_enemy] if extra_enemy else [])

    print(f"\n{'=' * 40}")
    if extra_enemy:
        print(f"  ВНИМАНИЕ! Сразу два врага: {enemy['name']} и {extra_enemy['name']}!")
    else:
        print(f"  Встреча с врагом: {enemy['name']}!")
    print(f"{'=' * 40}")

    while player['hp'] > 0 and active_enemies:

        process_burn(active_enemies)
        active_enemies = [e for e in active_enemies if e['hp'] > 0]
        if not active_enemies:
            break

        input_output.start_player_turn(player['ap'])
        player['ap'] = player['max_ap']
        player['mana'] = min(player['maxmana'], player['mana'] + 10)

        while player['ap'] > 0 and player['hp'] > 0 and active_enemies:
            show_stats(player, active_enemies)
            choice = input_output.choose_action()

            if choice == "1":
                t = input_output.choose_target(active_enemies)
                attack(player, active_enemies[t])
                if active_enemies[t]['hp'] <= 0:
                    input_output.enemy_defeated(active_enemies[t]['name'])
                    active_enemies.pop(t)
                player['ap'] -= 1

            elif choice == "2":
                if player['ap'] < 2:
                    input_output.show_warrning_not_enougth_mana()
                    continue
                t = input_output.choose_target(active_enemies)
                old_min, old_max = player['min_atk'], player['max_atk']
                player['min_atk'] *= 2
                player['max_atk'] *= 2
                attack(player, active_enemies[t])
                player['min_atk'], player['max_atk'] = old_min, old_max
                if active_enemies[t]['hp'] <= 0:
                    input_output.enemy_defeated(active_enemies[t]['name'])
                    active_enemies.pop(t)
                player['ap'] -= 2

            elif choice == "3":
                result = use_ability(player, active_enemies)
                active_enemies = [e for e in active_enemies if e['hp'] > 0]
                if result:
                    player['ap'] -= 1

            elif choice == "4":
                if use_potion(player):
                    player['ap'] -= 1

            elif choice == "5":
                player['ap'] = 0

            else:
                input_output.wrong_choice()
                
        if not active_enemies:
            break
        
        input_output.start_enemies_turn()
        for e in active_enemies:
            if e['stunned']:
                input_output.show_enemy_stun_status(e['name'])
                e['stunned'] = False
                continue

            e['ap'] = e['max_ap']
            while e['ap'] > 0 and player['hp'] > 0 and e['hp'] > 0:
                actions = ["weak"]
                
                if e['ap'] >= 2:
                    actions.append("strong")
                
                if e['potions'] and e['hp'] <= e['maxhp'] * 0.7:
                    actions.append("potion")
                
                choice = random.choice(actions)
                
                if choice == "weak":
                    input_output.enemy_make_weak_attack(e['name'])
                    attack(e, player)
                    e['ap'] -= 1
                    
                elif choice == "strong":
                    input_output.enemy_make_strong_attack(e['name'])
                    old_min, old_max = e['min_atk'], e['max_atk']
                    e['min_atk'] = int(e['min_atk'] * 1.5)
                    e['max_atk'] = int(e['max_atk'] * 1.5)
                    attack(e, player)
                    e['min_atk'], e['max_atk'] = old_min, old_max
                    e['ap'] -= 2
                    
                elif choice == "potion":
                    heal = e['potions'].pop(0)
                    e['hp'] = min(e['maxhp'], e['hp'] + heal)
                    input_output.enemy_heals(e['name'],heal,e['hp'],e['maxhp'])
                    e['ap'] -= 1

    if not active_enemies:
        reward = random.randint(20, 50)
        if extra_enemy:
            reward = int(reward * 1.5)
        player['score'] += reward
        input_output.fight_victory_call(reward)
        if random.random() < 0.5:
            player['potions'].append(random.randint(20, 40))
            input_output.potion_found()
        return True
    return False