from .entity import Entity


class Hero(Entity):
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
