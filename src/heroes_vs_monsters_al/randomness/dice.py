from random import *

class Dice:

    def __init__(self, max:int, min:int=1) -> None:
        self._min_dice = min
        self._max_dice = max

    @property
    def max_dice(self) -> int:
        return self._max_dice

    @max_dice.setter
    def max_dice(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError(f"max_dice need to be int, given {type(value).__name__}")
        self._max_dice = value

    @property
    def min_dice(self) -> int:
        return self._min_dice

    @min_dice.setter
    def min_dice(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError(f"min_dice need to be int, given {type(value).__name__}")
        self._min_dice = value