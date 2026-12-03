from career import generate_championship
from database import load_db
from models import Team

from simulation import simulate_match


def main() -> None:
    teams: dict[int, Team] = load_db()

    championship: dict[int, list[tuple[Team, Team]]] = generate_championship(list(teams.values()))

    pontuacao: dict[Team, int] = {team: 0 for team in teams.values()}

    for rounds in championship.values():
        for home, away in rounds:
            score: dict[Team, int] = simulate_match(home, away, False)
            if score[home] == score[away]:
                pontuacao[home] += 1
                pontuacao[away] += 1
            elif score[home] > score[away]:
                pontuacao[home] += 3
            else:
                pontuacao[away] += 3

    pontuacao = dict(sorted(pontuacao.items(), key=lambda item: item[1], reverse=True))

    for colocacao, time in pontuacao.items():
        print(f"{time}: {colocacao}")


if __name__ == "__main__":
    main()