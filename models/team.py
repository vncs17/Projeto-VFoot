from .player import Player

class Team():
    def __init__(self, name: str, id: int) -> None:
        self.name: str = name
        self.id: int = id
        self.players: dict[str, list[Player]] = {x: [] for x in ["gk", "cb", "mf", "st"]}

    def add_player(self, position: str, player: Player) -> None:
        self.players[position].append(player)
    