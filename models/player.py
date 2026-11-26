class Player():
    def __init__(self, id: int, name: str, team_id: int, position: str, age: int, gk_talent: int, defense: int, passing: int, shooting: int) -> None:
        self.id: int = id
        self.name: str = name
        self.team_id: int = team_id
        self.position: str = position
        self.age: int = age
        self.gk_talent: int = gk_talent
        self.defense: int = defense
        self.passing: int = passing
        self.shooting: int = shooting
