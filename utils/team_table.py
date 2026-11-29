def print_team_table(teams) -> None:
    max_length = max(len(team.name) for team in teams.values())
    NUM_COLUMNS = 4
    for idx, team in enumerate(teams.values()):
        if (idx) % NUM_COLUMNS == 0 and idx != 0:
            print()
        print(f"[ {idx + 1:>2} ] {team.name:<{max_length}}", end="")
        print("   ", end="")
    print()