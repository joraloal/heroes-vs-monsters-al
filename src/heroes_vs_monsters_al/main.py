import random
import keyboard
import os

from .map import Map, Movement
from .fight import Fight
from .models import Human, Dwarf, Wolf, Orc, BabyDragon

ENNEMIES = {"W": "Wolf", "O": "Orc", "B": "BabyDragon"}

# Scan codes are layout independent (key names are localized on Windows,
# e.g. "echap" instead of "esc" on a French keyboard).
ESC_SCAN_CODE = 1
KEY_MOVES = {
    72: Movement.UP,
    80: Movement.DOWN,
    75: Movement.LEFT,
    77: Movement.RIGHT,
}


def wait_for_key() -> int:
    """Block until an arrow key or Esc is pressed, then wait for its release.

    Waiting for the release ignores the keyboard auto-repeat, so one press
    gives exactly one movement. Returns the scan code of the key.
    """
    while True:
        event = keyboard.read_event()
        if event.event_type == keyboard.KEY_DOWN and (
            event.scan_code in KEY_MOVES or event.scan_code == ESC_SCAN_CODE
        ):
            break
    key = event.scan_code
    # Swallow repeated KEY_DOWN events until the key is released
    while True:
        event = keyboard.read_event()
        if event.event_type == keyboard.KEY_UP and event.scan_code == key:
            return key


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def main() -> None:
    # Pick the hero
    clear()
    hero_pick = random.choice(["Human", "Dwarf"])
    if hero_pick == "Human":
        hero = Human()
    else:
        hero = Dwarf()
    print(f"Your hero is a {hero.__class__.__name__}!")

    # Initialize the map
    map_mat = Map()

    # Main game loop
    while map_mat.left_monster > 0:
        print(f"Monsters left: {map_mat.left_monster}")
        print(f"Hero position: ({map_mat.pos_x}, {map_mat.pos_y})")

        # Display the map with the hero's position and seen cases and monsters
        # when they are next to the hero (from UP DOWN LEFT RIGHT)
        print("Map:")
        for i, row in enumerate(map_mat.map):
            for j, _ in enumerate(row):
                if (i, j) == (map_mat.pos_x, map_mat.pos_y):
                    print("H", end=" ")
                elif map_mat.case_seen[i][j]:
                    if map_mat.map[i][j] == "":
                        print(".", end=" ")
                    else:
                        print(map_mat.map[i][j], end=" ")
                else:
                    print("?", end=" ")
            print()

        # Check for fighting
        if (map_mat.pos_x, map_mat.pos_y) in map_mat.pos_monsters:
            print(
                f"You encountered a monster: {ENNEMIES[map_mat.map[map_mat.pos_x][map_mat.pos_y]]}!"
            )
            match map_mat.map[map_mat.pos_x][map_mat.pos_y]:
                case "W":
                    enemy = Wolf()
                case "O":
                    enemy = Orc()
                case "B":
                    enemy = BabyDragon()
                case _:
                    pass
            fight = Fight([hero], [enemy])
            won = fight.run()
            if won:
                print("You won the fight!")
                map_mat.left_monster -= 1
                map_mat.remove_monster()
            else:
                print("You lost the fight. Game over.")
                return

        print("Use the arrow keys to move, Esc to exit the game")
        key = wait_for_key()
        if key == ESC_SCAN_CODE:
            print("Goodbye!")
            return
        map_mat.move(KEY_MOVES[key])

        clear()
    print("Congratulations! You have defeated all the monsters.")
