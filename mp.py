import input_output

def withMP(entity, max):
    mp_entity = dict(
        entity = entity,
        current = max,
        max = max
    )
    def is_enough(amount):
        return mp_entity['current'] >= amount

    def try_spend_mp(mana):
        if mp_entity['current'] - mana < 0:
            return False
        mp_entity['current'] -= mana
        return True
            
    def restore(mana):
        mp_entity['current'] += mana
        if mp_entity['current'] > mp_entity['max']:
            mp_entity['current'] = mp_entity['max']

    def spend(amount):
        mp_entity['current'] -= amount
        if mp_entity['current'] < 0:
            mp_entity['current'] = 0

    mp_entity.update(
        {
            "is_enough": is_enough,
            "try_spend_mp": try_spend_mp,
            "restore": restore,
            "spend": spend
        }   
    )

    entity["mp"] = mp_entity

