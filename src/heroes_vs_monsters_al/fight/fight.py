import logging
from collections import deque
from operator import itemgetter


from ..models import Hero, Enemy, Entity

logger = logging.getLogger(__name__)


class Fight:
    def __init__(self, heroes, enemies):
        self.heroes: list[Hero] = heroes
        self.enemies: list[Enemy] = enemies
        self._set_turn_order()
        self.victory = None
        self._running = True

    def _set_turn_order(self):
        # Roll initiative
        entities = []

        # This order is making the hero act first in case of equal initiative roll
        for entity in [*self.enemies, *self.heroes]:
            initiative = entity.roll_initiative()
            entities.append((initiative, entity))

        self.turn_order: deque[Entity] = deque(
            t[1] for t in sorted(entities, key=itemgetter(0))
        )

    @property
    def running(self):
        return self._running

    def run(self) -> bool:
        """Resolve the fight completely"""
        while self.running:
            self.take_turn()

        return self.victory

    def take_turn(self):
        """Resolve a single turn of the fight. Both entities are updated, and the defending entity will attack next"""
        attacker = self.turn_order.pop()
        target_pool = self.enemies if attacker.is_hero else self.heroes
        defender = attacker.target(target_pool)
        damage = attacker.attack()
        logger.debug(f"{attacker} attacks {defender} for {damage} damage")

        defender.defend(damage)

        # If defender is dead, remove it from its team
        if not defender.alive:
            logger.debug(f"{defender} died.")
            target_pool.remove(defender)
            self.turn_order.remove(defender)

        # If the team is defeated, the fight is over, return True if heroes won
        if not target_pool:
            self._running = False
            self.cleanup()
            self.victory = attacker.is_hero

        self.turn_order.appendleft(attacker)

    def cleanup(self):
        for hero in self.heroes:
            hero.full_heal()
