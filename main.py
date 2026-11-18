from random import randint
from time import sleep

PROB_CHANCE = 15
PROB_PENALTY = 5
PROB_PENALTY_GOAL = 67
PROB_GOAL = 10


def main():
    teams = {i: 0 for i in ["A","B"]}

    simulation = input("Assistir partida? [S/N] ").lower() == "s"

    # Match Simulation
    for minute in range(1, 91):
        
        # Print time
        if simulation:
            print(f"{minute}\'", end="")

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