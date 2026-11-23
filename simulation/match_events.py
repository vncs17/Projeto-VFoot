from simulation.d100 import d100
from time import sleep
from models.team import Team

def simulate_attack(possession: Team, defending: Team, score, simulation, home, away):
    # Goal Chance
    prob_chance = round((possession.mf_quality / (possession.mf_quality + defending.cb_quality * 4)) * 100)
    if d100() <= prob_chance:
        if simulation:
            print(f" O {possession.name} tem uma grande chance de fazer o gol!", end="")
            for i in range(3):
                print(".", end="", flush=True)
                sleep(1)
            print()
            # sleep(1)

        if simulate_penalty(possession, defending, score, simulation, home, away):
            return True

        # Goal
        prob_goal = round((possession.st_quality / (possession.st_quality + defending.gk_quality * 3)) * 100)
        if not simulate_goal(possession, defending, prob_goal, score, simulation, home, away) and simulation:
            print("E eles erraram!")
            sleep(1)

        return True
    return False


def simulate_penalty(possession: Team, defending: Team, score, simulation, home, away):
    # Penalty
    PROB_PENALTY = 1
    if d100() <= PROB_PENALTY:
        if simulation:
            print("E é pênalti!")
            sleep(1)
            print("O jogador se prepara para a cobrança")
            for i in range(3):
                print(".", end="")
                sleep(1)
            sleep(2)

        # Penalty Goal
        PROB_PENALTY_GOAL = 67
        if not simulate_goal(possession, defending, PROB_PENALTY_GOAL, score, simulation, home, away) and simulation:
            print("E ele errou a cobrança!!")
            sleep(1.5)

        return True
    return False


def simulate_goal(possession: Team, defending: Team, prob_goal, score, simulation, home, away):
    if d100() <= prob_goal:
        score[possession] += 1
        if simulation:
            print(f"Gol do time {possession.name}!    {home.name} {score[home]}-{score[away]} {away.name}")
            sleep(1.5)
        return True
    return False