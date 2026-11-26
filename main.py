from models import Team, Player
from simulation import simulate_match
import csv


def main():
    players: dict[int, Player] = {}
    teams: dict[int, Team] = {}

    with open("database/clubs_db.csv", "r", encoding="utf-8-sig") as file:
        clubs = csv.DictReader(file)

        for club in clubs:
            club_id = int(club["id"])
            teams[club_id] = Team(name=club["name"], id=club_id)

    with open("database/players_db.csv", "r", encoding="utf-8-sig") as file:
        athletes = csv.DictReader(file, delimiter=";")

        for athlete in athletes:
            player_id = int(athlete["player_id"])
            players[player_id] = (Player(
                id=int(athlete["player_id"]),
                name=athlete["name"],
                team_id=int(athlete["team_id"]),
                position=athlete["position"],
                age=int(athlete["age"]),
                gk_talent=int(athlete["gk_talent"]),
                defense=int(athlete["defense"]),
                passing=int(athlete["passing"]),
                shooting=int(athlete["shooting"])
            ))

            teams[int(athlete["team_id"])].add_player(athlete["position"], players[int(athlete["player_id"])])

    for team in teams.values():
        print(team.name)
        for pos, player_list in team.players.items():
            print(" " * 5 + pos, end= " ")
            for plyer in player_list:
                print(plyer.name + ", ", end="")
            print()

    # max_length = max(len(team.name) for team in teams)
    # NUM_COLUMNS = 4
    # for idx, team in enumerate(teams):
    #     if (idx) % NUM_COLUMNS == 0 and idx != 0:
    #         print()
    #     print(f"[ {idx + 1:>2} ] {team.name:<{max_length}}", end="")
    #     print("   ", end="")
    # print()

    # home = teams[int(input("Qual o time da casa? ")) - 1]
    # away = teams[int(input("Qual o time visitante? ")) - 1]

    # is_watching = input("Assistir partida [S/N]? ").lower() == "s"

    # score = simulate_match(home, away, is_watching)

    # # Print result
    # print(f"Resultado: {home.name} {score[home]}-{score[away]} {away.name}")

                
if __name__ == "__main__":
    main()