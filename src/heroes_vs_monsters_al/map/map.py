from random import randint

class Map:
    def __init__(self) -> None:
        self.map = [["" for _ in range(15)] for _ in range(15)]
        self._left_monster = 0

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