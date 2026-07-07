from game_data import active_enemies
import input_output

def withHP(entity, max):
    hp_entity = dict(
        entity = entity,
        current = max,
        max = max
    )

    def is_alive():
        return hp_entity['current'] > 0 

    def die():
        if not entity.get('is_player', False):
            active_enemies.remove(entity)
            input_output.enemy_defeated(entity['name'])

    def spend(damage):
        hp_entity['current'] -= damage
        input_output.got_damage(entity, damage)
        if hp_entity['current'] < 0:
            hp_entity['current'] = 0
            die()
            
    def restore(heal):
        hp_entity['current'] += heal
        if hp_entity['current'] > hp_entity['max']:
            hp_entity['current'] = hp_entity['max']

    hp_entity.update(
        {
            "spend": spend,
            "restore": restore,
            "is_alive": is_alive
        }   
    )

    entity["hp"] = hp_entity
    return entity

