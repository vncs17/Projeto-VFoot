from simulation.d100 import d100


def goal_prob(attacking: float, defending: float) -> float:
    """
    Calculate the probability of scoring a goal.

    The attacking quality is compared against the defending quality,
    which is multiplied by a defense factor.

    Parameters:
        attacking (float): The attacking team's striker quality
        defending (float): The defending team's goalkeeper quality

    Returns:
        float: The probability of scoring, as a percentage
    """
    defense_multiplier = 5
    percent = 100
    return round((attacking / (attacking + defending * defense_multiplier)) * percent)


def possession_change(attacking_average: float, defending_average: float) -> float:
    """
    Calculate the probability of the attacking team keeping possession.

    Parameters:
        attacking_average (float): The current team's overall quality
        defending_average (float): The opposing team's overall quality

    Returns:
        float: The probability of keeping possession, as a percentage
    """
    percent = 100
    return round(attacking_average / (attacking_average + defending_average) * percent)


def simulate_chance(attacking: float, defending: float) -> bool:
    """
    Determine if the attacking team will be given a scoring chance.

    Parameters:
        attacking (float): The attacking team's midfield quality
        defending (float): The defending team's center-back quality

    Returns:
        bool: True if the attacking team gets a chance, False otherwise
    """

    defense_multiplier = 4
    percent = 100
    prob_chance = round((attacking / (attacking + defending * defense_multiplier)) * percent)
    return d100() <= prob_chance


def simulate_goal(prob_goal: float) -> bool:
    """
    Determine if a scoring chance results in a goal.

    Parameters:
        prob_goal (float): The probability of scoring, as a percentage

    Returns:
        bool: True if the goal is scored, False otherwise
    """
    return d100() <= prob_goal


def simulate_penalty() -> bool:
    """
    Determine if a penalty is awarded during the match.

    Returns:
        bool: True if a penalty is awarded, False otherwise
    """
    PROB_PENALTY: float = 1
    return d100() <= PROB_PENALTY


