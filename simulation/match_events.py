from simulation.d100 import d100


def goal_prob(attacking: float, defending: float) -> float:
    defense_multiplier = 5
    percent = 100
    return round((attacking / (attacking + defending * defense_multiplier)) * percent)


def possession_change(attacking_average: float, defending_average: float) -> float:
    percent = 100
    return round(attacking_average / (attacking_average + defending_average) * percent)


def simulate_chance(attacking: float, defending: float) -> bool:
    """
    Determines if the attacking team will be given a chance
    Parameters:
        attacking (int): The possession team mield-fielders quality
        defending (int): The defending team defense quality
    Return:
        bool: Return if the attacking team gets a chance
    """

    defense_multiplier = 4
    percent = 100
    prob_chance = round((attacking / (attacking + defending * defense_multiplier)) * percent)
    return d100() <= prob_chance


def simulate_goal(prob_goal: float) -> bool:
    return d100() <= prob_goal


def simulate_penalty() -> bool:
    PROB_PENALTY: float = 1
    return d100() <= PROB_PENALTY


