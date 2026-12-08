# Galaxy Defender

**COMP120 – Python Game Development Assignment**

**Group members:**
- Evgenii John Jason (EJ) Mateo – 301093429
- Nikita Forrester – 301409289
- Alhassana Barry-Nsan – 301567265

**GitHub repository:** [paste your comp120_assignment3 URL here]

---

## Description and Objective

Galaxy Defender is a space shooter. Aliens are invading Earth from the top of the screen and you pilot the last defence ship at the bottom. Shoot the aliens before they get past you.

**Objective:** reach **500 points** to save the galaxy.

## Player Interaction

The player uses the keyboard: the arrow keys (or A/D) move the ship, SPACE shoots, P pauses, and ENTER starts or restarts the game. Messages on screen tell the player what's happening (start screen, level up, lost a life, pause, win, game over).

## Main Features

- A ship that moves left and right and shoots lasers
- Three enemy types with different speed, movement and points
- Score, lives and level shown at the top of the screen
- 5 levels: enemies get faster and appear more often as you level up
- Collision detection (bullets hitting aliens, aliens hitting the ship)
- Start screen, pause, level-up messages, and win and game over screens with play again

## Game Rules

- Each alien you shoot gives you points:
  - Red alien (slow, falls straight down): **10 points**
  - Orange diamond (fast diver, appears from Level 2): **20 points**
  - Purple alien (zig-zags side to side, appears from Level 3): **30 points**
- Every 100 points you go up a level. Higher levels spawn more aliens, and they move faster.
- You start with **3 lives**. You lose a life when:
  - an alien crashes into your ship, or
  - an alien gets past you to the bottom of the screen.
- **Win:** reach 500 points.
- **Lose:** run out of lives.

## How to Run

1. Install Python 3 (Tkinter is included with the standard Windows/macOS Python installer).
2. Open a terminal in the project folder.
3. Run:

```
python main.py
```

## Controls

| Key | Action |
|---|---|
| ← / → or A / D | Move left / right |
| SPACE (hold) | Shoot |
| P | Pause / resume |
| ENTER | Start game / play again |

## Project Files

```
GalaxyDefender/
|-- main.py            Starts the game window
|-- game.py            Game class: game loop, controls, spawning, collisions, messages
|-- game_objects.py    GameObject abstract parent class
|-- player.py          Player ship
|-- enemy.py           Enemy parent class + BasicEnemy, FastEnemy, ZigZagEnemy
|-- bullet.py          Player's laser shots
|-- score_manager.py   Score and level tracking
|-- settings.py        Game constants (screen size, speeds, win score, colours)
|-- README.md
```

## Main Classes

- **GameObject** (abstract): parent of everything on screen. Stores position, size and colour, and handles moving shapes on the canvas, collision checks and destroying objects.
- **Player**: the ship. Moves left/right inside the screen, fires bullets with a cooldown and keeps track of lives.
- **Bullet**: a laser shot that travels up and removes itself when it leaves the screen.
- **Enemy**: parent class for aliens. Falls down and knows how many points it is worth.
  - **BasicEnemy**, **FastEnemy**, **ZigZagEnemy**: the three alien types, each with different speed, points, shape or movement.
- **ScoreManager**: keeps the score and level and decides when the player has won.
- **Game**: runs the window, keyboard input, game loop, enemy spawning, collisions and start/level-up/pause/game-over messages.

## OOP Principles

### Encapsulation
- `Player` stores lives in the private attribute `__lives` and the shooting cooldown in `__cooldown`. Other code can't change them directly. It has to use `lose_life()`, `get_lives()`, `is_alive()` and `shoot()`.
- `ScoreManager` keeps `__score` and `__level` private. The only way to change the score is `add_points()`, which rejects negative values and updates the level automatically.

### Inheritance
- `Player`, `Bullet` and `Enemy` all inherit from `GameObject`, reusing `shift()`, `get_bounds()`, `collides_with()` and `destroy()`.
- `BasicEnemy`, `FastEnemy` and `ZigZagEnemy` inherit from `Enemy`, reusing its points, falling movement and `has_reached_bottom()`.

### Polymorphism
- Every game object has `move()` and `draw()`, but they behave differently: bullets move up, enemies move down, `ZigZagEnemy` overrides `move()` to bounce side to side, and `FastEnemy` overrides `draw()` to draw a diamond.
- In `Game.game_loop()`, one loop calls `obj.move()` on every bullet and enemy without checking what type it is.

### Abstraction
- `GameObject` is an abstract class (it uses Python's `abc` module) with two abstract methods, `draw()` and `move()`. It can't be created directly. Every child class must provide its own version, and the details of how each object draws and moves are hidden inside that class.

## Python Libraries Used

- `tkinter`: window, canvas graphics and keyboard input
- `abc`: abstract base class and abstract methods
- `random`: enemy spawn positions, enemy types and background stars

## Testing

We tested:
- The game starts, runs and closes without errors.
- The ship can't leave the screen on either side.
- Bullets destroy aliens, and the score goes up by the correct amount for each alien type.
- Levels go up every 100 points, and new alien types appear at Levels 2 and 3.
- Lives go down when an alien hits the ship or gets past it.
- Zig-zag aliens bounce off the edges and stay on screen.
- The win screen appears at 500 points, and the game over screen appears at 0 lives.
- Pause/resume and play again work.
- `GameObject` can't be created directly (abstract class), and `__lives` can't be accessed from outside `Player`.

## Group Contributions

- **EJ Mateo:** Developed the game code (all classes and the four OOP principles), tested and debugged the game, and wrote the README.
- **Nikita Forrester:** Set up the GitHub repository and project management (milestone, issues, branch and commit, collaborator access) and prepared the screenshot evidence document.
- **Alhassana Barry-Nsan:** Set up the GitHub repository and project management (milestone, issues, branch and commit, collaborator access) and prepared the screenshot evidence document.
