from .character import Character

class Adventurer(Character):
    def __init__(self, owner):
        super().__init__()
        self.name = "joe"
        self.owner = owner

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "max_health": self._max_health,
            "health": self._health
        }

    def from_dict(self, data) -> None:
        merged = self.__dict__ | data
        for key in merged:
            self.__dict__[key] = merged[key]

    def set_name(self, value) -> bool:
        if len(value) > 10:
            return False
        self.name = value
        return True