import logging

from .test_fight import test_initiative

logger = logging.getLogger(__name__)


def main():
    logging.basicConfig(level=logging.DEBUG)
    test_initiative()
