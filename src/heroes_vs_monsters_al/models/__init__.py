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


class Hero(Entity):
    pass


class Enemy(Entity):
    pass


class Human(Hero):
    def __init__(self):
        self.str_bonus = 1
        self.end_bonus = 1
        super().__init__()


class Dwarf(Hero):
    def __init__(self):
        self.end_bonus = 2
        super().__init__()


class Wolf(Enemy):
    def __init__(self):
        self.loot = [Leather()]
        super().__init__()


class Orc(Enemy):
    def __init__(self):
        self.str_bonus = 1
        self.loot = [Gold()]
        super().__init__()


class BabyDragon(Enemy):
    def __init__(self):
        self.end_bonus = 1
        self.loot = [Gold(), Leather()]
        super().__init__()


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


if __name__ == "__main__":
    gimli = Dwarf()
    fenrir = Wolf()
    thrall = Orc()
    print(gimli)
    print(fenrir.loot)
    print(thrall.loot)
