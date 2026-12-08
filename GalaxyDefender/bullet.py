# bullet.py
# INHERITANCE: Bullet is a child of GameObject.

from game_objects import GameObject
from settings import BULLET_COLOR


class Bullet(GameObject):
    """A laser shot fired by the player. Travels straight up."""

    def __init__(self, canvas, x, y):
        super().__init__(canvas, x, y, 4, 12, BULLET_COLOR)
        self.speed = 12
        self.draw()

    def draw(self):
        self.canvas.create_rectangle(
            self.x, self.y, self.x + self.width, self.y + self.height,
            fill=self.color, outline="", tags=self.tag
        )

    def move(self):
        # POLYMORPHISM: bullets move UP, enemies move DOWN (same method name)
        self.shift(0, -self.speed)
        if self.y + self.height < 0:   # gone off the top of the screen
            self.destroy()
