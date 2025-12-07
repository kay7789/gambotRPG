from .characters.adventurer import Adventurer

class Player:
    def __init__(self, game, id, name="no name",) -> None:
        self.game = game
        self.name = name
        self.id = id
        self._money = 0.0
        self.adventurer = Adventurer(self)

    @property
    def user(self):
        return self.game.bot.get_user(self.id)
    
    @property
    def money(self) -> float:
        return self._money
    
    @money.setter
    def money(self, value) -> None:
        self._money = value
    
    @property
    def money_string(self) -> str:
        return str(round(self.money, 2))
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "money": self.money,
            "adventurer": self.adventurer.to_dict()
        }
    
    def from_dict(self, data) -> None:
        #merge save data with defaults
        merged = self.__dict__ | data
        for key in merged:
            setattr(self, key, merged[key])

        #unpack objects
        self.adventurer = Adventurer(self)
        self.adventurer.from_dict(merged["adventurer"])
