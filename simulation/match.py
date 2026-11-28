from models import Team
from simulation.d100 import d100
from simulation.match_events import goal_prob, possession_change, simulate_chance, simulate_goal, simulate_penalty
import simulation.display as display

def simulate_match(home: Team, away: Team, is_watching: bool, testing: bool=False) -> dict[Team, int]:
    """
    Simulate a football match between two teams.

    The simulation runs for 90 minutes, handling scoring chances,
    goals, penalties and possession changes. If watching is enabled,
    match events are displayed in the terminal.

    Parameters:
        home (Team): The home team
        away (Team): The away team
        is_watching (bool): Whether to display match events

    Returns:
        dict[Team, int]: A dictionary containing each team's
                         final score, indexed by Team objects
    """
    score: dict[Team, int] = {x: 0 for x in [home, away]}
    qualities: dict[Team, dict[str, float]] = {
        team: {
            # ** Represents dict unpacking
            **{position: team.position_quality(position) for position in ("gk", "cb", "mf", "st")},
            "overall": team.overall_quality()
        }
        for team in (home, away)
    }
   
    INITIAL_MINUTE: int = 1
    FINAL_MINUTE: int = 90
    possession: Team = home
    defending: Team = away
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

    if not is_watching and not testing:
        display.not_watching()

    return score