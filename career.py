
from random import shuffle

from career import generate_calendar
from database import load_db
from models.team import Team


def main() -> None:
    teams: dict[int, Team] = load_db()
    rand_teams: list[Team] = list(teams.values())
    shuffle(rand_teams)
    for team in rand_teams:
        print(team)

    # print_team_table(teams)

    # chosen_team = input("Qual time você escolhe? ")


    generate_calendar(teams)



if __name__ == "__main__":
    main()