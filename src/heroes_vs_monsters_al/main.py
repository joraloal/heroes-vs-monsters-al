import random

from .map import Map, Movement
from .fight import Fight
from .models import Wolf, Orc, BabyDragon

ENNEMIES = {"W": Wolf(), "O": Orc(), "B": BabyDragon()}

def main() -> None:

    # Pick the hero
    hero_pick = random.choice(["Human", "Dwarf"])
    if hero_pick == "Human":
        from .models import Human
        hero = Human()
    else:
        from .models import Dwarf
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
                    if (i, j) in map_mat.pos_monsters:
                        print(map_mat.map[i][j], end=" ")
                    else:
                        print(".", end=" ")
                else:
                    print("?", end=" ")
            print()

        # Check for fighting
        if (map_mat.pos_x, map_mat.pos_y) in map_mat.pos_monsters:
            print(f"You encountered a monster: {map_mat.map[map_mat.pos_x][map_mat.pos_y]}!")
            fight = Fight(hero, ENNEMIES[map_mat.map[map_mat.pos_x][map_mat.pos_y]])
            result = fight.run()
            if result == hero:
                print("You won the fight!")
                map_mat.left_monster -= 1
                map_mat.pos_monsters.remove((map_mat.pos_x, map_mat.pos_y))
            else:
                print("You lost the fight. Game over.")
                return

        # Get the player's move
        move = input("Enter your move (UP, DOWN, LEFT, RIGHT): ").upper()
        if move in ["UP", "DOWN", "LEFT", "RIGHT"]:
            map_mat.move(Movement[move])
        else:
            print("Invalid move. Please try again.")

    print("Congratulations! You have defeated all the monsters.")