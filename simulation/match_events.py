from models.team import Team
from simulation.d100 import d100


def goal_prob(attacking, defending):
    defense_multiplier = 3
    percent = 100
    return round((attacking / (attacking + defending * defense_multiplier)) * percent)


def possession_change(attacking_average, defending_average):
    percent = 100
    return round(attacking_average / (attacking_average + defending_average) * percent)


def simulate_chance(attacking: int, defending: int):
    defense_multiplier = 3
    percent = 100
    prob_chance = round((attacking / (attacking + defending * defense_multiplier)) * percent)
    return d100() <= prob_chance


def simulate_goal(prob_goal):
    return d100() <= prob_goal


def simulate_penalty():
    PROB_PENALTY = 1
    return d100() <= PROB_PENALTY


