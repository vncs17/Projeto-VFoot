from time import sleep

def dots(wait_time: float) -> None:
    """
    Print three dots with a delay between each one.

    Parameters:
        wait_time (float): The delay between dots, in seconds
    """

    for _ in range(3):
        print(". ", end="", flush=True)
        sleep(wait_time)


def show_chance(team: str) -> None:
    """
    Display a message announcing a scoring chance for a team.

    Parameters:
        team (str): The name of the attacking team
    """

    print(f" O {team} tem uma grande chance de fazer o gol!", end="")
    dots(1)
    print()

def show_penalty() -> None:
    """Display the penalty announcement and simulate the preparation."""

    print("E é pênalti!")
    sleep(1)
    print("O jogador se prepara para a cobrança", end="")
    dots(1)
    sleep(2)


def show_miss(miss_type: str) -> None:
    """
    Display a message indicating that a scoring attempt was missed.

    Parameters:
        miss_type (str): The type of missed attempt ("penalty" or "chance")
    """

    if miss_type == "penalty":
        print("   E ele errou a cobrança!!")
        sleep(1.5)

    elif miss_type == "chance":
        print("   E eles erraram!")
        sleep(1)


def show_goal(scored, home, away, score) -> None:
    """
    Display the goal announcement and the updated scoreboard.

    Parameters:
        scored (str): The name of the team that scored
        home (str): The home team's name
        away (str): The away team's name
        score (str): The current match score
    """

    print(f"   Gol do time {scored}!   {home} {score} {away}")
    sleep(1.5)


def show_skip() -> None:
    """Print a blank line to separate match events."""

    print()


def show_half_time() -> None:
    """Display the half-time announcement."""

    print("Intervalo!")
    sleep(4)


def show_minute(minute: int) -> None:
    """
    Display the current match minute.

    Parameters:
        minute (int): The current minute of the match
    """

    print(f"{minute}\'", end="", flush=True)


def not_watching() -> None:
    """Display a message while the match result is being generated."""

    print("🎲 Resultado sendo gerado", end="")
    dots(1)
    print()

def wait(time: float) -> None:
    """
    Pause the program execution for a specified amount of time.

    Parameters:
        time (float): The delay duration, in seconds
    """
    
    sleep(time)