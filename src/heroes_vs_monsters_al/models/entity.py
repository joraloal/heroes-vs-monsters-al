import abc
import random

from ..randomness import D4, D6, D20


class Entity(abc.ABC):
    STATS = ["STR", "END"]

    def __init__(self):
        for stat in self.STATS:
            setattr(self, "_base_" + stat.lower(), sum(D6.roll(4, best=3)))
        # initialise HP
        self._max_hp = self.end + self.modifier("end")
        self._hp = self.max_hp

    @property
    def hp(self):
        return self._hp

    @property
    def max_hp(self):
        return self._max_hp

    @property
    def str(self):
        return self._base_str + getattr(self, "str_bonus", 0)

    @property
    def end(self):
        return self._base_end + getattr(self, "end_bonus", 0)

    def modifier(self, stat: str):
        return min(2, getattr(self, stat) // 5 - 1)

    @property
    def stats(self):
        return {"HP": self.hp, "STR": self.str, "END": self.end}

    def attack(self):
        """Calculate the base damage done by the character, with the current equipped weapon (weapons currently not implemented).
        Returns the damage done before any reduction by the defending entity. These are meant to be calculated in Entity.defend().
        """
        # For now, just roll the damage. Idea: Implement damage types, weapons, ...
        # Base damage roll is 1D4 + STR_MOD, minimum 1 damage
        damage = max(1, D4.roll() + self.modifier("str"))
        return damage

    def defend(self, damage: int):
        """Calculates the final amount of damage taken after reductions, and updates the character's current HP accordingly."""
        # For now, just take the damage. Idea: Armor and damage reductions
        self._hp = max(0, self.hp - damage)

    @property
    def alive(self):
        """Returns True if the entity is alive, False otherwise. In this context, "Alive" means having HP greater than zero"""
        return self.hp > 0

    def target(self, entities: list[Entity]):
        """Targeting strategy. By default, target a random Entity"""
        return random.choice(entities)

    def roll_initiative(self):
        """Draw a random number to determine turn order duringa fight. By default, roll a D20" """
        return D20.roll()

    def full_heal(self):
        self._hp = self.max_hp

    def __repr__(self) -> str:
        stats = self.stats
        return f"{type(self).__name__}({stats=})"

    def __str__(self) -> str:
        return f"{type(self).__name__} ({self.hp}/{self.max_hp})"
