# score_manager.py
# ENCAPSULATION: score and level are private. The only way to change the score
# is add_points(), which also works out the level automatically.

from settings import POINTS_PER_LEVEL, WIN_SCORE, MAX_LEVEL


class ScoreManager:
    """Keeps track of the score and the current level."""

    def __init__(self):
        self.__score = 0
        self.__level = 1

    def add_points(self, points):
        """Add points and return True if the player just levelled up."""
        if points <= 0:          # ignore bad values
            return False
        old_level = self.__level
        self.__score += points
        self.__level = min(self.__score // POINTS_PER_LEVEL + 1, MAX_LEVEL)
        return self.__level > old_level

    def get_score(self):
        return self.__score

    def get_level(self):
        return self.__level

    def has_won(self):
        return self.__score >= WIN_SCORE
