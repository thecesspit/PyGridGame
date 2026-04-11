# define a PC class - a character with place holders for Skills and Inventory.
from Objects.Character import Character

class Inventory:
    def __init__(self, inventory = None):
        self._inventory = []

    def __repr__(self):
        return f"Inventory: {self._inventory}"

class Skills:
    def __init__(self, skills = None):
        self._skills = []

    def __repr__(self):
        return f"Skills {self._skills}"


class PlayerCharacter(Character):
    """A player-controlled character. Has inventory and skills."""
    def __init__(self, name: str, hp: int, max_hp: int):
        super().__init__(name, hp, max_hp)       # initialises Character (stats, location)
        self.inv = Inventory()
        self.skills = Skills()

    def status(self, full = False):
        """Print the character's name and current HP."""
        print(f"{self._name}  —  HP: {self._hp} / {self._max_hp} - Alive: {self._alive_status}")
        if full:
            self._stats.status()
            print(self._location)
            print(self.skills)
            print(self.inv)



