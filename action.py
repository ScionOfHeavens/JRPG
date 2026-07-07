def get_from_ability(entity, name, param):
    return next(filter(lambda ab: ab["name"] == name, entity["actions"]))[param]

def get_action(entity, configs):
    extra_condition = configs.pop("condition", lambda: True)
    extra_spend = configs.pop("spend", lambda:None)
    spend = lambda: entity["ap"]["spend"](action["cost_ap"]) or extra_spend()
    execute = configs.pop("execute", lambda:None)
    action = {
        "name": configs.pop("name", "action"),
        "cost_ap": configs.pop("cost_ap", 0),
        "condition": lambda: (entity["ap"]["is_enough"](action["cost_ap"]) and extra_condition()),
        "execute": lambda: (spend() or execute())
    }
    action.update(configs)

    return action