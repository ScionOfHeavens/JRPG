import input_output

def withMP(entity, max):
    mp_entity = dict(
        entity = entity,
        current = max,
        max = max
    )

    def spend_mana(mana):
        mp_entity['current'] -= mana
        if mp_entity['current'] < 0:
            mp_entity['current'] = 0
            
    def restore_mana(mana):
        mp_entity['current'] += mana
        if mp_entity['current'] > mp_entity['max']:
            mp_entity['current'] = mp_entity['max']

    mp_entity.update(
        {
            "spend_mana":spend_mana,
            "restore_mana": restore_mana
        }   
    )

    entity["mp"] = mp_entity
    return entity

