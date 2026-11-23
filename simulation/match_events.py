from simulation.d100 import d100
from models.team import Team

def simulate_attack(possession: Team, defending: Team):
    prob_chance = round((possession.mf_quality / (possession.mf_quality + defending.cb_quality * 4)) * 100)
    return d100() <= prob_chance


def simulate_penalty():
    PROB_PENALTY = 1
    return d100() <= PROB_PENALTY


def simulate_goal(prob_goal):
    return d100() <= prob_goal

def goal_message(scored, home, away, score):
    return f"   Gol do time {scored}!   {home} {score} {away}"