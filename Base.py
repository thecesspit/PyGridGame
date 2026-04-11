import random
from enum import Enum

from Objects.Map import *
from Objects.PlayerCharacter import *

# --- Demo ---
if __name__ == "__main__":
    # Create Map
    grid = GridMap(20, 20)
    grid.generate_random(wall_chance=0.50, seed=22)
    grid.display()

    # Create a Player
    pc1 = Player("PC1", PlayerLocation(0, 0), PCStats(1,2,3,4,10))

    # Place the player on the first passable tile found
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_passable(x, y):
                grid.place_object(pc1.PlayerLocation(x, y))
                break
        if grid.player:
            break

    # Place a couple of movable objects
    placed = 0
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_passable(x, y) and grid._object_at(x, y) is None:
                grid.place_object(MapObject("Crate", "O", x, y))
                placed += 1
                if placed == 4:
                    break
        if placed == 4:
            break

    print("=== Initial Objects ===")
    grid.display()

    print(f"\nPlayer starts at ({grid.player.x}, {grid.player.y})")
    # Demo some moves
    moves = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    directions = ["right", "down", "left", "up"]

    print("\n--- Moving player: right, down, left, up ---")
    for (dx, dy), label in zip(moves, directions):
        success = grid.move_player(dx, dy)
        status = "ok" if success else "blocked"
        print(f"  Move {label}: {status} -> now at ({grid.player.x}, {grid.player.y})")
    grid.move_player(0,1)
    print("\n=== Objects After Moves ===")
    grid.display()
