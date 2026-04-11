from asyncio.windows_events import NULL

from Objects.Map import Location, GridMap


class Stats:
    def __init__(self, stg: int=1, dex: int=1, con: int=1, wis: int=1):
        self.stg = stg
        self.dex = dex
        self.con = con
        self.wis = wis
    def __repr__(self):
        print(f"Strength: {self.stg} \nDexterity: {self.dex} \nConstitution: {self.con} \nWisdom: {self.wis}")
    def status(self):
        print(f"Strength: {self.stg} \nDexterity: {self.dex} \nConstitution: {self.con} \nWisdom: {self.wis}")

class Character:
    """A game character with a name, and hp and stats."""
    def __init__(self, name: str, hp: int, max_hp: int):
        self._name = name
        self._max_hp = max_hp
        self._hp = min(hp, max_hp)  # Clamp HP on init just in case
        self._alive_status = True
        self._stats = Stats(2,2,2,2)
        self._location = Location( "Map1",0,0)

    # ── Properties ────────────────────────────────────────────────
    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = value.strip()

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int):
        if not isinstance(value, int):
            raise TypeError("HP must be an integer.")
        self._hp = max(0, min(value, self._max_hp))

    @property
    def max_hp(self) -> int:
        return self._max_hp

    @max_hp.setter
    def max_hp(self, value: int):
        """Set max HP directly. Use set_max_hp() for the warning behaviour."""
        if not isinstance(value, int) or value <= 0:
            raise ValueError("Max HP must be a positive integer.")
        self._max_hp = value
        self._hp = min(self._hp, self._max_hp)

    @property
    def alive_status(self) -> bool:
        return self._alive_status

    # ── Methods ───────────────────────────────────────────────────
    def status(self, full = False):
        """Print the character's name and current HP."""
        print(f"{self._name}  —  HP: {self._hp} / {self._max_hp} - Alive: {self._alive_status}")
        if full:
            self._stats.status()
            print(self._location)

    def decrement_hp(self, amount: int = 1):
        """Reduce HP by amount (default 1). HP will not drop below 0."""
        if amount < 0:
            raise ValueError("Decrement amount must be non-negative.")
        self._hp = max(0, self._hp - amount)
        if self._hp <= 0:
            self._alive_status = False
        else:
            self._alive_status = True

    def increment_hp(self, amount: int = 1):
        """Increase HP by amount (default 1). HP will not exceed Max HP."""
        if amount < 0:
            raise ValueError("Increment amount must be non-negative.")
        self._hp = min(self._max_hp, self._hp + amount)

    def set_max_hp(self, new_max: int) -> str | None:
        """
        Change Max HP. If the new max is less than current HP, HP is clamped
        down to the new max and a warning string is returned.
        Returns None when no clamping is needed.
        """
        if not isinstance(new_max, int) or new_max <= 0:
            raise ValueError("Max HP must be a positive integer.")

        warning = None
        if new_max < self._hp:
            warning = (
                f"Warning: new Max HP ({new_max}) is less than current HP "
                f"({self._hp}). HP has been clamped to {new_max}."
            )

        self._max_hp = new_max
        self._hp = min(self._hp, self._max_hp)
        return warning

    def __repr__(self):
        return (
            f"Character(name={self._name!r}, "
            f"hp={self._hp}, max_hp={self._max_hp})"
        )

    @property
    def stats(self):
        return self._stats

