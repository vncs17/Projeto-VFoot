import csv
from models import Player, Team

def load_db()  -> dict[int, Team]:
    """
    Loads the entire database, placing Player inside their Clubs

    Return:
        dict[int, Team]: Dict with all the teams
    """
    teams: dict[int, Team] = {}

    # Load clubs
    with open("database/clubs_db.csv", "r", encoding="utf-8-sig") as file:
        clubs: csv.DictReader = csv.DictReader(file, delimiter=";")

        for club in clubs:
            club_id: int = int(club["id"])
            teams[club_id] = Team(name=club["name"], id=club_id)

    # Load players into clubs
    with open("database/players_db.csv", "r", encoding="utf-8-sig") as file:
        players: csv.DictReader = csv.DictReader(file, delimiter=";")

        for player in players:
            athlete: Player = Player(
                id=int(player["player_id"]),
                name=player["name"],
                team_id=int(player["team_id"]),
                position=player["position"],
                age=int(player["age"]),
                gk_talent=int(player["gk_talent"]),
                defense=int(player["defense"]),
                passing=int(player["passing"]),
                shooting=int(player["shooting"])
            )

            teams[athlete.team_id].add_player(athlete.position, athlete)
    
    return teams

