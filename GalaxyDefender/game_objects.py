# game_objects.py
# ABSTRACTION: GameObject is an abstract class. It says what every object in
# the game MUST be able to do (draw and move), but leaves HOW to each child class.
# You can't create a GameObject directly, only its children.

from abc import ABC, abstractmethod


class GameObject(ABC):
    """Abstract parent class for everything that appears on the screen."""

    # Counter used to give every object its own unique canvas tag
    _next_id = 0

    def __init__(self, canvas, x, y, width, height, color):
        self.canvas = canvas
        self.x = x              # top-left corner
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        self._active = True     # False once the object is destroyed

        # A unique tag lets us move/delete all of this object's shapes at once
        GameObject._next_id += 1
        self.tag = "obj" + str(GameObject._next_id)

    @abstractmethod
    def draw(self):
        """Draw the object on the canvas. Each child class draws itself differently."""
        pass

    @abstractmethod
    def move(self):
        """Move the object one step. Each child class moves differently."""
        pass

    def shift(self, dx, dy):
        """Move the object's position and its shapes on the canvas by dx, dy."""
        self.x += dx
        self.y += dy
        self.canvas.move(self.tag, dx, dy)

    def get_bounds(self):
        """Return the object's box as (left, top, right, bottom)."""
        return (self.x, self.y, self.x + self.width, self.y + self.height)

    def collides_with(self, other):
        """Return True if this object's box overlaps another object's box."""
        left, top, right, bottom = self.get_bounds()
        o_left, o_top, o_right, o_bottom = other.get_bounds()
        return left < o_right and right > o_left and top < o_bottom and bottom > o_top

    def is_active(self):
        return self._active

    def destroy(self):
        """Remove the object from the screen."""
        self._active = False
        self.canvas.delete(self.tag)
