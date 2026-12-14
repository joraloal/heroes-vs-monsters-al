from random import randint
from enum import Enum

class Movement(Enum):
    UP = (-1, 0)
    DOWN = (1, 0)
    LEFT = (0, -1)
    RIGHT = (0, 1)

class Map:

    SIZE = 15

    def __init__(self) -> None:
        self.map = [["" for _ in range(self.SIZE)] for _ in range(self.SIZE)]
        self.case_seen = [[False for _ in range(self.SIZE)] for _ in range(self.SIZE)]
        self.case_seen[0][0], self.case_seen[1][0], self.case_seen[0][1] = True, True, True  # The hero starts at (0, 0)
        self._pos = [0, 0]

        self._left_monster = 10
        self._pos_monsters = set()
        self.spawn_monsters()

    @property
    def map(self) -> list[list[str]]:
        return list(list(row) for row in self._map)

    @map.setter
    def map(self, value: list[list[str]]) -> None:
        self._map = value

    @property
    def left_monster(self) -> int:
        return self._left_monster

    @left_monster.setter
    def left_monster(self, value: int) -> None:
        self._left_monster = value

    @property
    def pos_x(self) -> int:
        return self._pos[0]

    @pos_x.setter
    def pos_x(self, value: int) -> None:
        self._pos[0] = value

    @property
    def pos_y(self) -> int:
        return self._pos[1]

    @pos_y.setter
    def pos_y(self, value: int) -> None:
        self._pos[1] = value

    @property
    def pos_monsters(self) -> set[tuple[int, int]]:
        return set(self._pos_monsters)

    def remove_monster(self) -> None:
        """Remove monster defeated when the fight has been win.
        """
        self._pos_monsters.remove((self.pos_x, self.pos_y))

    def move(self, movement:Movement) -> None:
        """Move character in the map to explore it. Check if the movement is
        possible or not.

        Args:
            movement (Movement): Enum of movement (UP, DOWN, LEFT, RIGHT)
        """
        if movement.value[1] < 0 and self.pos_y >= 1:  # Left
            self.pos_y += movement.value[1]
            self.case_seen[self.pos_x][self.pos_y] = True
            self.check_seen()
        elif movement.value[1] > 0 and self.pos_y <= self.SIZE - 2:  # Right
            self.pos_y += movement.value[1]
            self.case_seen[self.pos_x][self.pos_y] = True
            self.check_seen()
        elif movement.value[0] > 0 and self.pos_x <= self.SIZE - 2:  # Up
            self.pos_x += movement.value[0]
            self.case_seen[self.pos_x][self.pos_y] = True
            self.check_seen()
        elif movement.value[0] < 0 and self.pos_x >= 1:  # Down
            self.pos_x += movement.value[0]
            self.case_seen[self.pos_x][self.pos_y] = True
            self.check_seen()

    def check_seen(self):
        """Check every movements to uncover the map
        """
        x, y = self.pos_x, self.pos_y
        if x == 0:
            self.case_seen[x+1][y] = True
        elif x == self.SIZE-1:
            self.case_seen[x-1][y] = True
        else:
            self.case_seen[x+1][y] = True
            self.case_seen[x-1][y] = True

        if y == 0:
            self.case_seen[x][y+1] = True
        elif y == self.SIZE-1:
            self.case_seen[x][y-1] = True
        else:
            self.case_seen[x][y+1] = True
            self.case_seen[x][y-1] = True



    def spawn_monsters(self) -> None:
        """Spawn 10 monsters inside the map at the exception of (0, 0) where the
        hero starts. All monsters need to be at 2 distances from each other with
        UP, DOWN, LEFT or RIGHT. The choice of the monster is 50% Wolf "W", 40%
        Orc "O" and 10% Baby Dragon "B".
        """
        while len(self.pos_monsters) < self.left_monster:
            x = randint(0, self.SIZE - 1)
            y = randint(0, self.SIZE - 1)
            if (x, y) != (0, 0) and (x, y) not in self.pos_monsters:
                if all(abs(x - mx) + abs(y - my) >= 2 for mx, my in self.pos_monsters):
                    self._pos_monsters.add((x, y))
                    monster_type = "W" if randint(1, 10) <= 5 else ("O" if randint(1, 10) <= 9 else "B")
                    self._map[x][y] = monster_type