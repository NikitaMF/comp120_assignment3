# game.py
# The Game class runs everything: the window, the controls, the game loop,
# spawning enemies, collisions, and the start / level-up / game-over messages.

import random
import tkinter as tk

from player import Player
from enemy import BasicEnemy, FastEnemy, ZigZagEnemy
from score_manager import ScoreManager
from settings import (WIDTH, HEIGHT, FRAME_DELAY, BG_COLOR, TEXT_COLOR,
                      WIN_SCORE)


class Game:
    """Controls the whole game."""

    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                                bg=BG_COLOR, highlightthickness=0)
        self.canvas.pack()

        self.state = "start"        # start, playing, paused, over
        self.keys_held = set()      # keys currently pressed down
        self.player = None
        self.enemies = []
        self.bullets = []
        self.scores = None
        self.loop_id = None         # id of the next scheduled frame

        # Keyboard controls
        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<KeyRelease>", self.on_key_release)

        self.show_start_screen()

    # ---------- Screens and messages ----------

    def draw_stars(self):
        """Random background stars."""
        for _ in range(80):
            x = random.randint(0, WIDTH)
            y = random.randint(0, HEIGHT)
            size = random.choice([1, 1, 2])
            self.canvas.create_oval(x, y, x + size, y + size,
                                    fill="white", outline="")

    def show_start_screen(self):
        self.canvas.delete("all")
        self.draw_stars()
        self.canvas.create_text(WIDTH / 2, 200, text="GALAXY DEFENDER",
                                fill="#4fc3f7", font=("Arial", 36, "bold"))
        self.canvas.create_text(
            WIDTH / 2, 330, fill=TEXT_COLOR, font=("Arial", 14),
            justify="center",
            text=("Aliens are invading! Shoot them before they reach Earth.\n\n"
                  "← → or A / D  -  move\n"
                  "SPACE  -  shoot\n"
                  "P  -  pause\n\n"
                  f"Reach {WIN_SCORE} points to win."))
        self.canvas.create_text(WIDTH / 2, 500, text="Press ENTER to start",
                                fill="#ffeb3b", font=("Arial", 18, "bold"))

    def show_flash_message(self, text, color="#ffeb3b"):
        """Show a message in the middle of the screen for 1.2 seconds."""
        self.canvas.delete("flash")
        self.canvas.create_text(WIDTH / 2, HEIGHT / 2, text=text, fill=color,
                                font=("Arial", 30, "bold"), tags="flash")
        self.root.after(1200, lambda: self.canvas.delete("flash"))

    def update_hud(self):
        """Update the score / lives / level text at the top."""
        self.canvas.itemconfig(
            self.hud,
            text=(f"Score: {self.scores.get_score()}    "
                  f"Level: {self.scores.get_level()}    "
                  f"Lives: {'♥ ' * self.player.get_lives()}"))

    # ---------- Controls ----------

    def on_key_press(self, event):
        key = event.keysym.lower()
        self.keys_held.add(key)

        if key == "return" and self.state in ("start", "over"):
            self.start_game()
        elif key == "p" and self.state in ("playing", "paused"):
            self.toggle_pause()

    def on_key_release(self, event):
        self.keys_held.discard(event.keysym.lower())

    def read_movement(self):
        """Turn the keys being held into a direction for the player."""
        left = "left" in self.keys_held or "a" in self.keys_held
        right = "right" in self.keys_held or "d" in self.keys_held
        if left and not right:
            self.player.direction = -1
        elif right and not left:
            self.player.direction = 1
        else:
            self.player.direction = 0

    def toggle_pause(self):
        if self.state == "playing":
            self.state = "paused"
            self.canvas.create_text(WIDTH / 2, HEIGHT / 2, text="PAUSED",
                                    fill=TEXT_COLOR, font=("Arial", 30, "bold"),
                                    tags="pause")
        else:
            self.state = "playing"
            self.canvas.delete("pause")
            self.schedule_next_frame()

    # ---------- Game flow ----------

    def start_game(self):
        """Reset everything and start a new game."""
        self.canvas.delete("all")
        self.draw_stars()
        self.enemies = []
        self.bullets = []
        self.scores = ScoreManager()
        self.player = Player(self.canvas, WIDTH / 2 - 20, HEIGHT - 60, WIDTH)
        self.hud = self.canvas.create_text(10, 10, anchor="nw", fill=TEXT_COLOR,
                                           font=("Arial", 14, "bold"))
        self.update_hud()
        self.state = "playing"
        self.show_flash_message("Level 1 - Defend the galaxy!")
        self.schedule_next_frame()

    def schedule_next_frame(self):
        # Cancel any frame already waiting so two loops never run at once
        if self.loop_id is not None:
            self.root.after_cancel(self.loop_id)
        self.loop_id = self.root.after(FRAME_DELAY, self.game_loop)

    def game_loop(self):
        """One frame of the game. Runs about 33 times a second."""
        self.loop_id = None
        if self.state != "playing":
            return

        # 1. Player movement and shooting
        self.read_movement()
        self.player.move()
        if "space" in self.keys_held:
            bullet = self.player.shoot()
            if bullet is not None:
                self.bullets.append(bullet)

        # 2. Spawn new enemies
        self.spawn_enemies()

        # 3. Move everything. POLYMORPHISM: every object has move(),
        #    but bullets, basic, fast and zig-zag enemies all move differently.
        for obj in self.bullets + self.enemies:
            obj.move()

        # 4. Collisions and enemies reaching the bottom
        self.check_collisions()

        # 5. Clean up destroyed objects
        self.bullets = [b for b in self.bullets if b.is_active()]
        self.enemies = [e for e in self.enemies if e.is_active()]

        self.update_hud()

        # 6. Win / lose checks
        if not self.player.is_alive():
            self.end_game(won=False)
            return
        if self.scores.has_won():
            self.end_game(won=True)
            return

        self.schedule_next_frame()

    def spawn_enemies(self):
        """Randomly create enemies. Higher levels = more, faster, tougher enemies."""
        level = self.scores.get_level()
        spawn_chance = 0.015 + 0.007 * level
        if random.random() > spawn_chance:
            return

        # Which enemy types are unlocked at this level
        enemy_types = [BasicEnemy]
        if level >= 2:
            enemy_types.append(FastEnemy)
        if level >= 3:
            enemy_types.append(ZigZagEnemy)

        enemy_class = random.choice(enemy_types)
        x = random.randint(10, WIDTH - 50)
        speed_bonus = (level - 1) * 0.5
        self.enemies.append(enemy_class(self.canvas, x, -30, speed_bonus))

    def check_collisions(self):
        for enemy in self.enemies:
            if not enemy.is_active():
                continue

            # Bullet hits enemy
            for bullet in self.bullets:
                if bullet.is_active() and bullet.collides_with(enemy):
                    bullet.destroy()
                    enemy.destroy()
                    if self.scores.add_points(enemy.points):
                        self.show_flash_message(
                            f"Level {self.scores.get_level()}!")
                    break

            if not enemy.is_active():
                continue

            # Enemy crashes into player
            if enemy.collides_with(self.player):
                enemy.destroy()
                self.player.lose_life()
                self.show_flash_message("Hit! -1 life", "#e53935")

            # Enemy gets past the player
            elif enemy.has_reached_bottom(HEIGHT):
                enemy.destroy()
                self.player.lose_life()
                self.show_flash_message("An alien got through! -1 life",
                                        "#e53935")

    def end_game(self, won):
        self.state = "over"
        self.canvas.delete("flash")
        if won:
            title, color = "YOU WIN!", "#66bb6a"
            message = "You saved the galaxy!"
        else:
            title, color = "GAME OVER", "#e53935"
            message = "The aliens got through..."

        self.canvas.create_text(WIDTH / 2, HEIGHT / 2 - 60, text=title,
                                fill=color, font=("Arial", 40, "bold"))
        self.canvas.create_text(
            WIDTH / 2, HEIGHT / 2 + 10, fill=TEXT_COLOR, font=("Arial", 16),
            justify="center",
            text=f"{message}\nFinal score: {self.scores.get_score()}")
        self.canvas.create_text(WIDTH / 2, HEIGHT / 2 + 80,
                                text="Press ENTER to play again",
                                fill="#ffeb3b", font=("Arial", 16, "bold"))
