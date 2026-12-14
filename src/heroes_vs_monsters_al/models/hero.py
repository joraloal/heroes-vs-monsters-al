from .entity import Entity
from .enemy import Enemy
from .item import Item
from ..randomness import D6


class Hero(Entity):
    is_hero = True

    def __init__(self):
        self.health_potions: int = 0
        self.inventory: list[Item] = []
        super().__init__()

    def use_health_potion(self):
        if self.health_potions <= 0:
            raise ValueError("No potion in inventory")

        heal = D6.roll()
        self._hp = min(self._max_hp, self._hp + heal)

        self.health_potions -= 1

    def refill_potions(self, amount: int):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.health_potions += amount

    def loot(self, creature: Enemy):
        self.inventory.extend(creature.loot)


class Human(Hero):
    def __init__(self):
        self.str_bonus: int = 1
        self.end_bonus: int = 1
        super().__init__()


class Dwarf(Hero):
    def __init__(self):
        self.end_bonus: int = 2
        super().__init__()
