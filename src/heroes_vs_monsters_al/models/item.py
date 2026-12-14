import abc

<<<<<<< Updated upstream
from ..randomness import Dice
from randomness import D4, D6


class Item(abc.ABC):
    @property
    def value(self):
        return self._value

    def __repr__(self):
        value = self.value
        return f"{type(self).__name__}({value=})"


class Leather(Item):
    def __init__(self):
        self._value = D4.roll()


class Gold(Item):
    def __init__(self):
        self._value = D6.roll()
