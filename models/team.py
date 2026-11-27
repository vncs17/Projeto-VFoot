from .player import Player

class Team():
    def __init__(self, name: str, id: int) -> None:
        self.name: str = name
        self.id: int = id
        self.players: dict[str, list[Player]] = {x: [] for x in ["gk", "cb", "mf", "st"]}

    def add_player(self, position: str, player: Player) -> None:
        self.players[position].append(player)

    def position_quality(self, pos: str) -> float:
        num_players = len(self.players[pos])
        num_players_bonus = 2 if pos != "gk" else 10
        average_passing = (sum(player.passing for player in self.players[pos]) / num_players)
        return average_passing * (num_players * num_players_bonus)

    def overall_quality(self) -> float:
        positions = ("cb", "mf", "st")
        qualities = [self.position_quality(pos) for pos in positions]
        num_players = [len(self.players[pos]) for pos in positions]
        overall = sum(qualities) / sum(num_players)
        return overall