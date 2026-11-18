from random import randint
from time import sleep

PROB_CHANCE = 15
PROB_PENALTY = 5
PROB_PENALTY_GOAL = 67
PROB_GOAL = 30


def main():
    teams = {i: 0 for i in ["A","B"]}

    simulation = True if input("Assistir partida? [S/N] ").lower() == "s" else False

    # Match Simulation
    for minute in range(1, 91):
        
        # Print time
        if simulation:
            print(f"{minute}\'", end="")

        # Simulation
        for team in teams:
            # Goal Chance
            if randint(1, 100) <= PROB_CHANCE:
                if simulation:
                    print(f" O time {team} tem uma grande chance de fazer o gol!")
                    sleep(2)

                # Penalty
                if randint(1, 100) <= PROB_PENALTY:
                    if simulation:
                        print("E é pênalti!")
                        sleep(1)
                        print("O jogador se prepara para a cobrança. . .")
                        sleep(4)

                    # Penalty Goal
                    if randint(1,100) <= PROB_PENALTY_GOAL:
                        teams[team] += 1
                        if simulation:
                            print(f"Gol do time {team}!    Time A {teams["A"]}-{teams["B"]} Time B")
                            sleep(1.5)
                        break
                    else:
                        if simulation:
                            print("E ele errou a cobrança!!")
                            sleep(1.5)


                # Goal
                elif randint(1,100) <= PROB_GOAL:
                    teams[team] += 1
                    if simulation:
                        print(f"Gol do time {team}!    Time A {teams["A"]}-{teams["B"]} Time B")
                        sleep(0.55)
                    break
                else:
                    if simulation:
                        print("E eles erraram!")
                        sleep(1)
                    break
        else:
            if simulation:
                print()

        # Sleep
        if minute == 45:
            if simulation:
                print("Intervalo!")
                sleep(2)
        else:
            if simulation:
                sleep(0.15)

    # Print result
    print(f"Resultado: Time A {teams["A"]}-{teams["B"]} Time B")
                

if __name__ == "__main__":
    main()