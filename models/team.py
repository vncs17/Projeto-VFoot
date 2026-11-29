from typing import Literal

from .player import Player

Position = Literal["gk", "cb", "mf", "st"]

class Team():
    def __init__(self, name: str, id: int) -> None:
        self.name: str = name
        self.id: int = id
        self.players: dict[str, list[Player]] = {x: [] for x in ["gk", "cb", "mf", "st"]}

    def add_player(self, position: Position, player: Player) -> None:
        if player.team_id == self.id:
            self.players[position].append(player)
        else:
            print("O jogador não pertence a esse time")

    def position_quality(self, pos: Position) -> float:
        attributes = {
            "gk": "gk_talent",
            "cb": "defense",
            "mf": "passing",
            "st": "shooting"
        }
        attribute = attributes[pos]

        num_players = len(self.players[pos])
        if num_players == 0:
            return 0
        num_players_bonus = 2 if pos != "gk" else 9
        average_attribute = (sum(getattr(player, attribute) for player in self.players[pos]) / num_players)
        return average_attribute * (num_players * num_players_bonus)

    def overall_quality(self) -> float:
        positions = ("gk", "cb", "mf", "st")
        num_players = [len(self.players[pos]) for pos in positions]
        if num_players == 0:
            return 0
        qualities = [self.position_quality(pos) for pos in positions]
        overall = sum(qualities) / sum(num_players)
        return overall


    def __str__(self) -> str:
        return f"{self.name}"