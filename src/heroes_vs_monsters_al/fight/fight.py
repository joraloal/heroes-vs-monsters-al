class Fight:
    def __init__(self, hero: Hero, enemy: Enemy):
        self.hero = hero
        self.enemy = enemy
        self.ally_turn = True

    def run(self) -> Entity:
        """Resolve the fight completely, and returns the victorious entity"""
        # Heroes always have initiative
        while self.hero.alive and self.enemy.alive:
            self.take_turn()

        return self.hero if self.hero.alive else self.enemy

    def take_turn(self):
        """Resolve a single turn of the fight. Both entities are updated, and the defending entity will attack next"""
        attacker, defender = (
            (self.hero, self.enemy) if self.ally_turn else (self.enemy, self.hero)
        )

        damage = attacker.attack()
        defender.defend(damage)

        self.ally_turn = not self.ally_turn
