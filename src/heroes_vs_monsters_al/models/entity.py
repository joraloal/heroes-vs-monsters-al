import abc

from randomness import Dice


class Entity(abc.ABC):
    STATS = ["STR", "END"]

    def __init__(self):
        for stat in self.STATS:
            setattr(self, "_base_" + stat.lower(), sum(Dice(6).roll(4, best=3)))
        # initialise HP
        self._hp = self.end + self.modifier("end")

    @property
    def hp(self):
        return self._hp

    @property
    def str(self):
        return self._base_str + getattr(self, "str_bonus", 0)

    @property
    def end(self):
        return self._base_end + getattr(self, "end_bonus", 0)

    def modifier(self, stat):
        return min(2, getattr(self, stat) // 5 - 1)

    @property
    def stats(self):
        return {"HP": self.hp, "STR": self.str, "END": self.end}

    def __repr__(self):
        stats = self.stats
        return f"{type(self).__name__}({stats=})"
