class Player():
    def __init__(self, id: int, name: str, team_id: int, position: str, age: int, gk_talent: int, defense: int, passing: int, shooting: int) -> None:
        """
        Initialize a player with their personal information and attributes.

        Parameters:
            id (int): The player's unique identifier
            name (str): The player's name
            team_id (int): The ID of the club the player belongs to
            position (str): The player's playing position
            age (int): The player's age
            gk_talent (int): The player's goalkeeping ability
            defense (int): The player's defensive ability
            passing (int): The player's passing ability
            shooting (int): The player's shooting ability
        """
        
        self.id: int = id
        self.name: str = name
        self.team_id: int = team_id
        self.position: str = position
        self.age: int = age
        self.gk_talent: int = gk_talent
        self.defense: int = defense
        self.passing: int = passing
        self.shooting: int = shooting
