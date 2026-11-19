from random import randint
from time import sleep
from math import round


PROB_CHANCE = 15
PROB_PENALTY = 5
PROB_PENALTY_GOAL = 67
PROB_GOAL = 10

INITIAL_MINUTE = 1
FINAL_MINUTE = 90


class Team():
    def __init__(self, name, gk_quality, cb_quality, mf_quality, st_quality):
        self.name = name
        self.gk_quality = gk_quality
        self.cb_quality = cb_quality
        self.mf_quality = mf_quality
        self.st_quality = st_quality
        self.first_possession = (self.cb_quality + self.mf_quality) / 2



def main():

    simulation = input("Assistir partida [S/N]? ").lower() == "s"

    time_a = Team("Time A", 9, 7, 8, 5)
    time_b = Team("Time B", 7, 6, 8, 9)

    prob_possession_a = round(time_a.first_possession / (time_a.first_possession + time_b.first_possession))
    prob_possession_b = round(time_b.first_possession / (time_a.first_possession + time_b.first_possession))
    max_prob_possession = time_a if prob_possession_a > prob_possession_b else prob_possession_b


    # Match Simulation
    for minute in range(INITIAL_MINUTE, FINAL_MINUTE + 1):
        
        # Print time
        if simulation:
            print(f"{minute}\'", end="")

        # Define possession
        if minute == INITIAL_MINUTE:
            rand_number = randint(1, 100)


        # Simulation
        for team in teams:
            if simulate_attack(team, teams, simulation):
                break
        else:
            if simulation:
                print()

        # Half-Time
        if minute == 45:
            if simulation:
                print("Intervalo!")
                sleep(2)
        else:
            if simulation:
                sleep(0.15)

    # Print result
    print(f"Resultado: Time A {teams["A"]}-{teams["B"]} Time B")


def simulate_attack(team, teams, simulation):
    # Goal Chance
    if randint(1, 100) <= PROB_CHANCE:
        if simulation:
            print(f" O time {team} tem uma grande chance de fazer o gol!")
            sleep(2)

        if simulate_penalty(team, teams, simulation):
            return True

        # Goal
        if not simulate_goal(team, teams, PROB_GOAL, simulation) and simulation:
            print("E eles erraram!")
            sleep(1)

        return True
    return False


def simulate_penalty(team, teams, simulation):
    # Penalty
    if randint(1, 100) <= PROB_PENALTY:
        if simulation:
            print("E é pênalti!")
            sleep(1)
            print("O jogador se prepara para a cobrança. . .")
            sleep(4)

        # Penalty Goal
        if not simulate_goal(team, teams, PROB_PENALTY_GOAL, simulation) and simulation:
            print("E ele errou a cobrança!!")
            sleep(1.5)

        return True
    return False


def simulate_goal(team, teams, prob_goal, simulation):
    if randint(1, 100) <= prob_goal:
        teams[team] += 1
        if simulation:
            print(f"Gol do time {team}!    Time A {teams["A"]}-{teams["B"]} Time B")
            sleep(1.5)

        return True
    return False
    
                
if __name__ == "__main__":
    main()