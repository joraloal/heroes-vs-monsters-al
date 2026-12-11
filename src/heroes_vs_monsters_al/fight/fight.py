class Fight:
    def __init__(self, hero, enemy):
        self.hero = hero
        self.enemy = enemy

    def run(self):
        # Heroes always have initiative
        ally_turn = True

        while self.hero.alive and self.enemy.alive:
            active, passive = (
                [self.hero, self.enemy] if ally_turn else [self.enemy, self.hero]
            )
            active.hit(passive)
            ally_turn = not ally_turn

        return self.hero if self.hero.alive else self.enemy
