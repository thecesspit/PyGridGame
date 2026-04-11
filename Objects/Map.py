import random
from enum import Enum

# --- Enums & Constants ---
class TileType(Enum):
    PASSABLE = "passable"
    IMPASSABLE = "impassable"

TILE_CHARS = {
    TileType.PASSABLE: ".",
    TileType.IMPASSABLE: "#",
}

# --- Grid Tile ---
class Tile:
    def __init__(self, tile_type: TileType = TileType.PASSABLE):
        self.tile_type = tile_type

    @property
    def passable(self) -> bool:
        return self.tile_type == TileType.PASSABLE

    def __repr__(self):
        return TILE_CHARS[self.tile_type]


# --- Movable Objects ---
class MapObject:
    """Base class for anything that can be placed on the map."""

    def __init__(self, name: str, symbol: str, x: int, y: int):
        self.name = name
        self.symbol = symbol
        self.x = x
        self.y = y

    def __repr__(self):
        return f"{self.name}({self.symbol}) at ({self.x}, {self.y})"

# --- Grid Objects ---
class GridMap:
    def __init__(self, width: int = 10, height: int = 10):
        self.width = width
        self.height = height
        self.tiles: list[list[Tile]] = [
            [Tile() for _ in range(width)] for _ in range(height)
        ]
        self.objects: list[MapObject] = []
        self.players: list[PlayerLocation] | None = None

    # -- Tile access --
    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def get_tile(self, x: int, y: int) -> Tile:
        if not self.in_bounds(x, y):
            raise IndexError(f"({x}, {y}) is out of bounds.")
        return self.tiles[y][x]

    def set_tile(self, x: int, y: int, tile_type: TileType):
        self.get_tile(x, y).tile_type = tile_type

    def is_passable(self, x: int, y: int) -> bool:
        return self.in_bounds(x, y) and self.get_tile(x, y).passable

    # -- Object management --
    def _object_at(self, x: int, y: int) -> MapObject | None:
        if self.player and self.player.x == x and self.player.y == y:
            return self.player
        return next((o for o in self.objects if o.x == x and o.y == y), None)

    def place_object(self, obj: MapObject):
        if not self.is_passable(obj.x, obj.y):
            raise ValueError(f"Cannot place {obj.name} on an impassable tile.")
        if isinstance(obj, PlayerLocation):
            self.player = obj
        else:
            self.objects.append(obj)

    def move_object(self, obj: MapObject, dx: int, dy: int) -> bool:
        """Move an object by (dx, dy). Returns True if successful."""
        nx, ny = obj.x + dx, obj.y + dy
        if not self.is_passable(nx, ny):
            return False
        blocker = self._object_at(nx, ny)
        if blocker is not None:
            return False
        obj.x, obj.y = nx, ny
        return True

    def move_player(self, dx: int, dy: int) -> bool:
        if self.player is None:
            raise RuntimeError("No player placed on the map.")
        return self.move_object(self.player, dx, dy)

    # -- Random generation --
    def generate_random(self, wall_chance: float = 0.25, seed: int | None = None):
        """Fill the map with a random mix of passable/impassable tiles."""
        rng = random.Random(seed)
        for y in range(self.height):
            for x in range(self.width):
                tile_type = (
                    TileType.IMPASSABLE
                    if rng.random() < wall_chance
                    else TileType.PASSABLE
                )
                self.tiles[y][x] = Tile(tile_type)

    # -- Display --
    def display(self):
        """Render the grid to stdout with a border."""
        obj_symbols: dict[tuple[int, int], str] = {
            (o.x, o.y): o.symbol for o in self.objects
        }
        if self.players:
            obj_symbols[(self.player.x, self.player.y)] = self.player.symbol

        border = "+" + "-" * (self.width * 2 - 1) + "+"
        print(border)
        for y in range(self.height):
            row_chars = []
            for x in range(self.width):
                if (x, y) in obj_symbols:
                    row_chars.append(obj_symbols[(x, y)])
                else:
                    row_chars.append(repr(self.tiles[y][x]))
            print("|" + " ".join(row_chars) + "|")
        print(border)
        print("Legend:  @ = Player  O = Object  . = Passable  # = Impassable")

class Location:
    def __init__(self, grid_map: str, x: int, y: int):
        self.map_name = grid_map # need to link this to a GridMap object later
        self.x = x
        self.y = y

    def __repr__(self):
        return(
        f"Map: {self.map_name} @: {self.x}, {self.y}"
        )
