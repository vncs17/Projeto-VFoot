from xxlimited import Str

from .player import Player

class Team():
    def __init__(self, name: str, id: int) -> None:
        """
        Initialize a team with its name, ID and an empty player roster.

        Parameters:
            name (str): The team's name
            id (int): The team's unique identifier
        """

        self.name: str = name
        self.id: int = id
        self.players: dict[str, list[Player]] = {x: [] for x in ["gk", "cb", "mf", "st"]}

    def add_player(self, position: str, player: Player) -> None:
        """
        Add a player to the team if they belong to it.

        Parameters:
            position (Position): The player's position in the team
            player (Player): The player to be added
        """

        if player.team_id == self.id:
            self.players[position].append(player)
        else:
            print("O jogador não pertence a esse time")

    def position_quality(self, pos: str) -> float:
        """
        Calculate the team's quality for a specific position.

        The quality is determined by the average of the players'
        corresponding attributes, multiplied by the number of players
        and a position-specific bonus.

        Parameters:
            pos (Position): The position to calculate the quality for

        Returns:
            float: The calculated quality for the position
        """
         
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
        """
        Calculate the team's overall quality based on all positions.

        The result is a weighted average of the quality of each position,
        considering the number of players in each one.

        Returns:
            float: The team's overall quality
        """

        positions = ("gk", "cb", "mf", "st")
        num_players = [len(self.players[pos]) for pos in positions]
        if sum(num_players) == 0:
            return 0
        qualities = [self.position_quality(pos) for pos in positions]
        overall = sum(qualities) / sum(num_players)
        return overall