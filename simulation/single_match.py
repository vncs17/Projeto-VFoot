from database.load_database import load_db
from models import Team
from simulation import simulate_match
from utils.team_table import print_team_table



def do_match(home: Team, away: Team) -> dict[Team, int]:
    is_watching = input("Assistir partida [S/N]? ").lower() == "s"
    score: dict[Team, int] = simulate_match(home, away, is_watching)
    return score
                
if __name__ == "__main__":
    teams: dict[int, Team] = load_db()
    print_team_table(teams)
    choosen_teams: list[Team] = []
    for i in range(2):
        choice: int = int(input(f"Escolha o {i + 1}º time: "))
        choosen_teams.append(teams[choice])
    score = do_match(choosen_teams[0], choosen_teams[1])
    print(score)