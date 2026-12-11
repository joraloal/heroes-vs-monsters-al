import abc

from ..randomness import Dice


class Entity(abc.ABC):
    STATS = ["STR", "END"]

    def __init__(self):
        for stat in self.STATS:
            setattr(self, "_base_" + stat.lower(), sum(Dice(6).roll(4, best=3)))
        # initialise HP
        self._max_hp = self.end + self.modifier("end")
        self._hp = self._max_hp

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

    def hit(self, entity: Entity):
        damage = max(1, Dice(4).roll() + self.modifier("str"))
        entity.take_damage(damage)

    @property
    def alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self._hp -= damage

    def __repr__(self):
        stats = self.stats
        return f"{type(self).__name__}({stats=})"
