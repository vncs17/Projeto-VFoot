from random import randint
from time import sleep
from models import Team
from simulation import simulate_match
import csv


def main():
    teams = []

    with open("clubs.csv", "r", encoding="utf-8") as file:
        clubs = csv.DictReader(file)

        for club in clubs:
            teams.append(Team(club["name"], int(club["gk_quality"]), int(club["cb_quality"]), int(club["mf_quality"]), int(club["st_quality"])))

    max_length = max(len(team.name) for team in teams)
    NUM_COLUMNS = 4
    for idx, team in enumerate(teams):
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