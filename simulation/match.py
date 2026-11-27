from models import Team
from simulation.d100 import d100
from simulation.match_events import goal_prob, possession_change, simulate_chance, simulate_goal, simulate_penalty
import simulation.display as display

def simulate_match(home: Team, away: Team, is_watching: bool) -> dict[Team, int]:
    """
    Simulate the match between home and away team

    Parameters:
        home (Team): Home team
        away (Team): Away team
        is_watching (bool): If it is to print the events

    Returns:
        dict[Team, int]: The result of the match
    """
    score = {x: 0 for x in [home, away]}
    qualities: dict[Team, dict[str, float]] = {
        team: {
            # ** Represents dict unpacking
            **{position: team.position_quality(position) for position in ("gk", "cb", "mf", "st")},
            "overall": team.overall_quality()
        }
        for team in (home, away)
    }

    print(qualities)
   
    INITIAL_MINUTE = 1
    FINAL_MINUTE = 90
    possession = home
    defending = away
    for minute in range(INITIAL_MINUTE, FINAL_MINUTE + 1):       
        # Print time
        if is_watching:
            display.show_minute(minute)

        if simulate_chance(qualities[possession]["mf"], qualities[defending]["cb"]):
            if is_watching:
                display.show_chance(possession.name)
                
            if simulate_penalty():
                if is_watching:
                    display.show_penalty()

                PROB_PENALTY_GOAL = 67
                if simulate_goal(PROB_PENALTY_GOAL):
                    score[possession] += 1

                    if is_watching:
                        display.show_goal(possession.name, home.name, away.name, f"{score[home]}-{score[away]}")

                elif is_watching:
                    display.show_miss("penalty")

            elif simulate_goal(goal_prob(qualities[possession]["st"], qualities[defending]["gk"])):
                score[possession] += 1

                if is_watching:
                    display.show_goal(possession.name, home.name, away.name, f"{score[home]}-{score[away]}")

            elif is_watching:
                display.show_miss("chance")

        elif is_watching:
            display.show_skip()
            
        prob_possession_change = possession_change(qualities[possession]["overall"], qualities[defending]["overall"])
        if d100() > prob_possession_change:
            possession, defending = defending, possession     

        # Half-Time
        if minute == 45:
            possession = away
            defending = home

            if is_watching:
                display.show_half_time()
        elif is_watching:
            display.wait(0.3)

    if not is_watching:
        display.not_watching()

    return score