from models import Team
from simulation.d100 import d100
from simulation.match_events import simulate_attack
from time import sleep

def simulate_match(home: Team, away: Team, simulation):
    score = {x: 0 for x in [home, away]}

    
    INITIAL_MINUTE = 1
    FINAL_MINUTE = 90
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

        if d100() > round(possession.average_quality / (possession.average_quality + defending.average_quality) * 100):
            possession, defending = defending, possession     

        # Half-Time
        if minute == 45 and simulation:
            print("Intervalo!")
            sleep(2)
        elif simulation:
            sleep(0.3)

    return score