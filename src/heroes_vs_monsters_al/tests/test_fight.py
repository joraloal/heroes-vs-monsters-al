import logging
import random

from ..models import Dwarf, Human, Orc, Wolf
from ..fight import Fight

logger = logging.getLogger(__name__)


def test_initiative():
    dwarf = Dwarf()
    human = Human()
    orc = Orc()
    wolf = Wolf()

    fight = Fight([dwarf, human], [orc, wolf])
    logger.debug(fight.turn_order)
    hero_won = fight.run()
    logger.debug("Heroes won" if hero_won else "Enemies won")
    logger.debug(f"{dwarf}, {human}")
