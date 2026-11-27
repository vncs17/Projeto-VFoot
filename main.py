from database import load_db
from models import Team, Player
from simulation import simulate_match
import csv


def main():
    teams: dict[int, Team] = load_db()

    max_length = max(len(team.name) for team in teams.values())
    NUM_COLUMNS = 4
    for idx, team in enumerate(teams.values()):
        if (idx) % NUM_COLUMNS == 0 and idx != 0:
            print()
        print(f"[ {idx + 1:>2} ] {team.name:<{max_length}}", end="")
        print("   ", end="")
    print()

    home = teams[int(input("Qual o time da casa? ")) - 1]
    away = teams[int(input("Qual o time visitante? ")) - 1]

    is_watching = input("Assistir partida [S/N]? ").lower() == "s"

    score = simulate_match(home, away, is_watching)

    # Print result
    print(f"Resultado: {home.name} {score[home]}-{score[away]} {away.name}")

                
if __name__ == "__main__":
    main()