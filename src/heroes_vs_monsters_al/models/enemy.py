from .entity import Entity
from .item import Gold, Leather


class Enemy(Entity):
    is_hero = False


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
