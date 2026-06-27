from game_data import active_enemies
import input_output

def withAP(entity, max):
    ap_entity = dict(
        entity = entity,
        current = max,
        max = max
    )
    def is_empty():
        return ap_entity['current'] == 0
    
    def is_enough(amount):
        return ap_entity['current'] > amount

    def try_spend_ap(amount):
        if ap_entity['current'] - amount < 0:
            return False
        ap_entity['current'] -= amount
        return True
    
    def spend(amount):
        ap_entity['current'] -= amount
        if ap_entity['current'] < 0:
            ap_entity['current'] = 0
            
    def restore_full():
        ap_entity['current'] = ap_entity['max']

    def empty():
        ap_entity['current'] = 0

    ap_entity.update(
        {
            "try_spend_ap": try_spend_ap,
            "restore_full": restore_full,
            "is_enough": is_enough,
            "is_empty": is_empty,
            "spend": spend,
            "empty": empty
        }   
    )

    entity["ap"] = ap_entity

