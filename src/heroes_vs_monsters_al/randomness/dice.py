from random import randint

class Dice:

    ONE_ROLL = 1
    ALL_NUMBER = 0

    def __init__(self, max_dice:int, min_dice:int=1) -> None:
        self._min_dice = min_dice
        self._max_dice = max_dice

    @property
    def max_dice(self) -> int:
        return self._max_dice

    @max_dice.setter
    def max_dice(self, value: int) -> None:
        self._max_dice = value

    @property
    def min_dice(self) -> int:
        return self._min_dice

    @min_dice.setter
    def min_dice(self, value: int) -> None:
        self._min_dice = value

    def roll(self, times:int=1, best:int=0) -> list[int] | int:
        """Roll the dice with his min and max on his stats. If times is 1, the
        function rolls multiple dice and the best select the number of best element
        rolls. best always need to be lower than times.

        Args:
            times (int, optional): Number of rolls. Defaults to 1.
            best (int, optional): Number of best numbers to choose. Defaults to 0.

        Returns:
            list[int] | int: Value of the rolls.
        """
        if times <= 0 or times < best:
            raise ValueError("Wrong parameter in Dice.roll")

        if times == self.ONE_ROLL:  # Only one roll
            return randint(self.min_dice, self.max_dice)

        res = []  # Multiple rolls
        for _ in range(times):
            res.append(randint(self.min_dice, self.max_dice))

        if best == self.ALL_NUMBER:
            return res
        return sorted(res, reverse=True)[:best]
