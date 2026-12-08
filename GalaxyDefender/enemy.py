# enemy.py
# INHERITANCE: Enemy is a child of GameObject, and BasicEnemy, FastEnemy and
# ZigZagEnemy are children of Enemy.
# POLYMORPHISM: each enemy type has its own draw() and/or move(), but the game
# just calls enemy.move() and enemy.draw() without caring which type it is.

from game_objects import GameObject
from settings import WIDTH


class Enemy(GameObject):
    """Parent class for all enemies. Falls straight down by default."""

    def __init__(self, canvas, x, y, width, height, color, speed, points):
        super().__init__(canvas, x, y, width, height, color)
        self.speed = speed
        self.points = points    # score earned for destroying this enemy
        self.draw()

    def draw(self):
        self.canvas.create_oval(
            self.x, self.y, self.x + self.width, self.y + self.height,
            fill=self.color, outline="white", tags=self.tag
        )

    def move(self):
        self.shift(0, self.speed)

    def has_reached_bottom(self, screen_height):
        return self.y > screen_height


class BasicEnemy(Enemy):
    """Slow red alien. Worth 10 points."""

    def __init__(self, canvas, x, y, speed_bonus=0):
        super().__init__(canvas, x, y, 36, 28, "#e53935", 2 + speed_bonus, 10)
        # Uses Enemy's draw() and move() as they are


class FastEnemy(Enemy):
    """Small orange diamond that dives quickly. Worth 20 points."""

    def __init__(self, canvas, x, y, speed_bonus=0):
        super().__init__(canvas, x, y, 24, 24, "#ff9800", 5 + speed_bonus, 20)

    def draw(self):
        # Diamond shape instead of an oval
        x, y, w, h = self.x, self.y, self.width, self.height
        self.canvas.create_polygon(
            x + w / 2, y, x + w, y + h / 2, x + w / 2, y + h, x, y + h / 2,
            fill=self.color, outline="white", tags=self.tag
        )


class ZigZagEnemy(Enemy):
    """Purple alien that weaves side to side. Worth 30 points."""

    def __init__(self, canvas, x, y, speed_bonus=0):
        self.side_speed = 4
        super().__init__(canvas, x, y, 34, 26, "#ab47bc", 2 + speed_bonus, 30)

    def move(self):
        # Bounce off the left and right edges while falling
        if self.x + self.side_speed < 0 or self.x + self.width + self.side_speed > WIDTH:
            self.side_speed = -self.side_speed
        self.shift(self.side_speed, self.speed)
