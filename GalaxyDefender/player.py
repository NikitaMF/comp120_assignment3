# player.py
# INHERITANCE: Player is a child of GameObject.
# ENCAPSULATION: lives and the shooting cooldown are private (__lives, __cooldown).
# Other classes can only change them through methods like lose_life().

from game_objects import GameObject
from bullet import Bullet
from settings import PLAYER_COLOR, STARTING_LIVES


class Player(GameObject):
    """The player's spaceship at the bottom of the screen."""

    SHOT_DELAY = 8   # frames to wait between shots

    def __init__(self, canvas, x, y, screen_width):
        super().__init__(canvas, x, y, 40, 30, PLAYER_COLOR)
        self.speed = 8
        self.direction = 0               # -1 = left, 0 = still, 1 = right
        self.__lives = STARTING_LIVES    # private
        self.__cooldown = 0              # private
        self.__screen_width = screen_width
        self.draw()

    def draw(self):
        x, y, w, h = self.x, self.y, self.width, self.height
        # Ship body (triangle)
        self.canvas.create_polygon(
            x + w / 2, y, x + w, y + h, x, y + h,
            fill=self.color, outline="white", tags=self.tag
        )
        # Engine flame
        self.canvas.create_rectangle(
            x + w / 2 - 4, y + h, x + w / 2 + 4, y + h + 6,
            fill="orange", outline="", tags=self.tag
        )

    def move(self):
        """Move left/right based on self.direction, without leaving the screen."""
        dx = self.direction * self.speed
        if self.x + dx < 0:
            dx = -self.x
        elif self.x + self.width + dx > self.__screen_width:
            dx = self.__screen_width - self.width - self.x
        self.shift(dx, 0)

        # Count down the shooting cooldown each frame
        if self.__cooldown > 0:
            self.__cooldown -= 1

    def shoot(self):
        """Fire a bullet if the cooldown is over. Returns a Bullet or None."""
        if self.__cooldown > 0:
            return None
        self.__cooldown = Player.SHOT_DELAY
        return Bullet(self.canvas, self.x + self.width / 2 - 2, self.y - 12)

    # Controlled access to the private __lives attribute
    def lose_life(self):
        if self.__lives > 0:
            self.__lives -= 1

    def get_lives(self):
        return self.__lives

    def is_alive(self):
        return self.__lives > 0
