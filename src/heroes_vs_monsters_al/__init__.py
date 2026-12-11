from .models import *
from .fight import Fight


def main():
    print("Test models")
    gimli = Dwarf()
    thrall = Orc()
    winner = Fight(gimli, thrall).run()
    print(winner)
