from models import Team
from simulation.d100 import d100
from simulation.match_events import simulate_attack, simulate_penalty, simulate_goal, goal_message
from time import sleep

def simulate_match(home: Team, away: Team, simulation):
    score = {x: 0 for x in [home, away]}
   
    INITIAL_MINUTE = 1
    FINAL_MINUTE = 90
    for minute in range(INITIAL_MINUTE, FINAL_MINUTE + 1):       
        # Print time
        if simulation:
            print(f"{minute}\'", end="", flush=True)

        # Define initial possession
        if minute == INITIAL_MINUTE:
            possession = home
            defending = away
        if minute == 46:
            possession = away
            defending = home

        # Simulation
        if simulate_attack(possession, defending):
            prob_goal = round((possession.st_quality / (possession.st_quality + defending.gk_quality * 3)) * 100)   

            # Print Message
            if simulation:
                print(f" O {possession.name} tem uma grande chance de fazer o gol!", end="")
                for i in range(3):
                    print(".", end="", flush=True)
                    sleep(1)
                print()
                # sleep(1)
                
            if simulate_penalty():
                if simulation:
                    print("E é pênalti!")
                    sleep(1)
                    print("O jogador se prepara para a cobrança", end="")
                    for i in range(3):
                        print(".", end="", flush=True)
                        sleep(1)
                    sleep(2)

                PROB_PENALTY_GOAL = 67
                if simulate_goal(PROB_PENALTY_GOAL):
                    score[possession] += 1

                    if simulation:
                        print(goal_message(possession.name, home.name, away.name, f"{score[home]-score[away]}"))
                        sleep(1.5)

                elif simulation:
                    print("E ele errou a cobrança!!")
                    sleep(1.5)

            elif simulate_goal(prob_goal):
                score[possession] += 1
                print(goal_message(possession.name, home.name, away.name, f"{score[home]}-{score[away]}"))
                sleep(1)

            elif simulation:
                print("E eles erraram!")
                sleep(1)

        elif simulation:
            print()
            
        prob_possession_change = round(possession.average_quality / (possession.average_quality + defending.average_quality) * 100)
        if d100() > prob_possession_change:
            possession, defending = defending, possession     

        # Half-Time
        if minute == 45 and simulation:
            print("Intervalo!")
            sleep(2)
        elif simulation:
            sleep(0.3)

    return score