import abc

from ..randomness import Dice


class Item(abc.ABC):
    @property
    def value(self):
        return self._value

    def __repr__(self):
        value = self.value
        return f"{type(self).__name__}({value=})"


class Leather(Item):
    def __init__(self):
        self._value = Dice(4).roll()


class Gold(Item):
    def __init__(self):
        self._value = Dice(6).roll()
