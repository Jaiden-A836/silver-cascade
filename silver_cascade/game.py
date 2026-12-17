"""Rules of Silver Cascade.

Movement is "Grid Stepper" (Discrete 4-way tile movement), the hazards are
"Falling Debris" (Top-down vertical rain of hazards) and the rules follow
"Wave Clear" (Eliminate all targets in every wave). All randomness comes from a seeded
generator, so the same seed always plays out the same way.
"""

from .base import (
    DIRECTIONS, DOWN, LEFT, LOST, RIGHT, RUNNING, UP, WAIT, WON,
    BaseGame, Hazard, clamp, ramp_tick, roll, sign,
)

WIDTH = 15
HEIGHT = 11
TURN_LIMIT = 84
TICK_MS = 487
LEVEL_NAME = "Wave"
REALTIME = False
JUMPING = False
DEFAULT_SEED = 682714228
HAZARD_COUNT = 4
TARGET_COUNT = 6


def random_cell(game, min_y, max_y):
    """A random cell between rows `min_y` and `max_y` that is not under the player."""
    cell = (0, min_y)
    for _ in range(16):
        cell = (snap_x(roll(game.rng, 0, WIDTH - 1)), roll(game.rng, min_y, max_y))
        if cell != (game.px, game.py):
            break
    return cell


def snap_x(x):
    """Spawn columns stay on the plain grid."""
    return x


def apply_movement(game, command):
    """Move one cell per turn in the chosen direction and stop at the walls."""
    dx, dy = DIRECTIONS.get(command, (0, 0))
    game.px = clamp(game.px + dx, 0, WIDTH - 1)
    game.py = clamp(game.py + dy, 0, HEIGHT - 1)



def spawn_hazard(game):
    """Debris starts somewhere in the upper half and falls one row per turn."""
    x, y = random_cell(game, 0, HEIGHT // 2)
    game.hazards.append(Hazard(x, y, 0, 1))


def advance_hazards(game):
    """Debris that leaves the bottom reappears at the top in a new column."""
    for hazard in game.hazards:
        hazard.y += hazard.dy
        if hazard.y >= HEIGHT:
            hazard.y = 0
            hazard.x = snap_x(roll(game.rng, 0, WIDTH - 1))



MAX_LIVES = 1
TIMER_LABEL = ""


WAVES = 6


def spawn_targets(game):
    """Each wave has one more target than the one before."""
    for _ in range(TARGET_COUNT + game.wave - 1):
        game.targets.append(random_cell(game, 0, HEIGHT - 1))


def evaluate_rules(game):
    """Clear every target to finish a wave. Finishing the last wave wins, a hazard
    hit or running out of turns loses."""
    game.collect_targets()
    if game.hazard_hit():
        game.status = LOST
        return
    if not game.targets:
        game.score += 25 * game.wave
        if game.wave >= WAVES:
            game.status = WON
            return
        game.wave += 1
        game.event = "level"
        spawn_targets(game)
    if game.turn >= TURN_LIMIT:
        game.status = LOST



class Game(BaseGame):
    """The complete state of one game."""

    LEVEL_NAME = LEVEL_NAME
    REALTIME = REALTIME
    JUMPING = JUMPING
    TIMER_LABEL = TIMER_LABEL
    TURN_LIMIT = TURN_LIMIT
    TICK_MS = TICK_MS

    def __init__(self, seed=DEFAULT_SEED):
        super().__init__(seed, WIDTH, HEIGHT, MAX_LIVES)
        self.px, self.py = snap_x(WIDTH // 2), HEIGHT - 1
        for _ in range(HAZARD_COUNT):
            spawn_hazard(self)
        spawn_targets(self)

    def step(self, command):
        """Play one turn. Does nothing once the game is over."""
        if self.status != RUNNING:
            return
        before = self.score
        self.event = "move"
        self.turn += 1
        apply_movement(self, command)
        advance_hazards(self)
        evaluate_rules(self)
        self.settle(before)

    def auto_input(self):
        """A simple computer player: walk towards the nearest target."""
        if not self.targets:
            return WAIT
        tx, ty = min(self.targets, key=lambda t: abs(t[0] - self.px) + abs(t[1] - self.py))
        dx, dy = tx - self.px, ty - self.py
        if abs(dx) >= abs(dy) and dx:
            return RIGHT if dx > 0 else LEFT
        if dy:
            return DOWN if dy > 0 else UP
        return WAIT
