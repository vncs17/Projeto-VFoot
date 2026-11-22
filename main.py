from random import randint
from time import sleep
import csv

PROB_PENALTY = 1
PROB_PENALTY_GOAL = 67


INITIAL_MINUTE = 1
FINAL_MINUTE = 90


class Team():
    def __init__(self, name, gk_quality, cb_quality, mf_quality, st_quality):
        self.name = name
        self.gk_quality = gk_quality
        self.cb_quality = cb_quality
        self.mf_quality = mf_quality
        self.st_quality = st_quality
        self.average_quality = (self.gk_quality + self.cb_quality + self.mf_quality + self.st_quality) / 4

    def first_possession(self):
        return (self.cb_quality + self.mf_quality) / 2


def main():
    # time_a = Team("Time A", 9, 7, 8, 5)
    # time_b = Team("Time B", 5, 6, 5, 7)

    teams = []

    with open("clubs.csv", "r") as file:
        clubs = csv.DictReader(file)

        for club in clubs:
            teams.append(Team(club["name"], int(club["gk_quality"]), int(club["cb_quality"]), int(club["mf_quality"]), int(club["st_quality"])))

    max_length = max(len(team.name) for team in teams)
    for idx, team in enumerate(teams):
        if (idx) % 4 == 0 and idx != 0:
            print()
        print(f"[ {idx + 1:>2} ] {team.name:<{max_length}}", end="")
        print("   ", end="")
    print()

    home = teams[int(input("Qual o time da casa? ")) - 1]
    away = teams[int(input("Qual o time visitante? ")) - 1]

    simulation = input("Assistir partida [S/N]? ").lower() == "s"

    score = simulate_match(home, away, simulation)

    # Print result
    print(f"Resultado: {home.name} {score[home]}-{score[away]} {away.name}")


def simulate_match(home: Team, away: Team, simulation):
    score = {x: 0 for x in [home, away]}

    for minute in range(INITIAL_MINUTE, FINAL_MINUTE + 1):       
        # Print time
        if simulation:
            print(f"{minute}\'", end="")

        # Define initial possession
        if minute == INITIAL_MINUTE:
            possession = home
            defending = away
        if minute == 46:
            possession = away
            defending = home


        # Simulation
        if not simulate_attack(possession, defending, score, simulation, home, away) and simulation:
            print()

        if randint(1, 100) > round(possession.average_quality / (possession.average_quality + defending.average_quality) * 100):
            possession, defending = defending, possession     

        # Half-Time
        if minute == 45 and simulation:
            print("Intervalo!")
            sleep(2)
        elif simulation:
            sleep(0.3)

    return score


def simulate_attack(possession: Team, defending: Team, score, simulation, home, away):
    # Goal Chance
    prob_chance = round((possession.mf_quality / (possession.mf_quality + defending.cb_quality * 4)) * 100)
    if randint(1, 100) <= prob_chance:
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
    if randint(1, 100) <= PROB_PENALTY:
        if simulation:
            print("E é pênalti!")
            sleep(1)
            print("O jogador se prepara para a cobrança")
            for i in range(3):
                print(".", end="")
                sleep(1)
            sleep(2)

        # Penalty Goal
        if not simulate_goal(possession, defending, PROB_PENALTY_GOAL, score, simulation, home, away) and simulation:
            print("E ele errou a cobrança!!")
            sleep(1.5)

        return True
    return False


def simulate_goal(possession: Team, defending: Team, prob_goal, score, simulation, home, away):
    if randint(1, 100) <= prob_goal:
        score[possession] += 1
        if simulation:
            print(f"Gol do time {possession.name}!    {home.name} {score[home]}-{score[away]} {away.name}")
            sleep(1.5)
        return True
    return False
    
                
if __name__ == "__main__":
    main()