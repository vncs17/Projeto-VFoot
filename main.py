from database import load_db
from models import Team
from simulation import simulate_match
from utils.team_table import print_team_table



def main():
    teams: dict[int, Team] = load_db()

    print_team_table(teams)

    home = teams[int(input("Qual o time da casa? "))]
    away = teams[int(input("Qual o time visitante? "))]

    is_watching = input("Assistir partida [S/N]? ").lower() == "s"

    score = simulate_match(home, away, is_watching)

    # Print result
    print(f"Resultado: {home.name} {score[home]}-{score[away]} {away.name}")

                
if __name__ == "__main__":
    main()