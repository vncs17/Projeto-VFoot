from time import sleep

def dots(wait_time: int):
    for _ in range(3):
        print(". ", end="", flush=True)
        sleep(wait_time)


def show_chance(team: str):
    print(f" O {team} tem uma grande chance de fazer o gol!", end="")
    dots(1)
    print()

def show_penalty():
    print("E é pênalti!")
    sleep(1)
    print("O jogador se prepara para a cobrança", end="")
    dots(1)
    sleep(2)


def show_miss(miss_type: str):
    if miss_type == "penalty":
        print("   E ele errou a cobrança!!")
        sleep(1.5)

    elif miss_type == "chance":
        print("   E eles erraram!")
        sleep(1)


def show_goal(scored, home, away, score):
    print(f"   Gol do time {scored}!   {home} {score} {away}")
    sleep(1.5)


def show_skip():
    print()


def show_half_time():
    print("Intervalo!")
    sleep(4)


def show_minute(minute: int):
    print(f"{minute}\'", end="", flush=True)


def not_watching():
    print("🎲 Resultado sendo gerado", end="")
    dots(1)
    print()

def wait(time: float):
    sleep(time)