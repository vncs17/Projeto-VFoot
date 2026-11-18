from random import randint
from time import sleep

PROB_CHANCE = 15
PROB_PENALTY = 5
PROB_PENALTY_GOAL = 67
PROB_GOAL = 30


def main():
    teams = {i: 0 for i in ["A","B"]}

    # Match Simulation
    for minute in range(1, 91):
        
        # Print time
        print(f"{minute}\'", end="")

        # Simulation
        for team in teams:
            # Goal Chance
            if randint(1, 100) <= PROB_CHANCE:
                print(f" O time {team} tem uma grande chance de fazer o gol!")
                sleep(2)

                # Penalty
                if randint(1, 100) <= PROB_PENALTY:
                    print("E é pênalti!")
                    sleep(1)
                    print("O jogador se prepara para a cobrança. . .")
                    sleep(4)

                    # Penalty Goal
                    if randint(1,100) <= PROB_PENALTY_GOAL:
                        teams[team] += 1
                        print(f"Gol do time {team}!    Time A {teams["A"]}-{teams["B"]} Time B")
                        sleep(1.5)
                        break
                    else:
                        print("E ele errou a cobrança!!")
                        sleep(1.5)


                # Goal
                elif randint(1,100) <= PROB_GOAL:
                    teams[team] += 1
                    print(f"Gol do time {team}!    Time A {teams["A"]}-{teams["B"]} Time B")
                    sleep(0.55)
                    break
                else:
                    print("E eles erraram!")
                    sleep(1)
                    break
        else:
            print()

        # Sleep
        if minute == 45:
            print("Intervalo!")
            sleep(2)
        else:
            sleep(0.15)

    # Print result
    print(f"Resultado: Time A {teams["A"]}-{teams["B"]} Time B")
                

if __name__ == "__main__":
    main()