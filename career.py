from random import shuffle

from career import generate_championship
from database import load_db
from models import Team


def main() -> None:
    teams: dict[int, Team] = load_db()

    championship = generate_championship(list(teams.values()))

    for _, i in championship.items():
        print(f"{_}:")
        for j, k in i:
            print("    " + j.name + " vs " + k.name)
            



if __name__ == "__main__":
    main()