"""
Snake Game - A classic snake game built with Pygame.

Controls:
    Arrow Keys / WASD - Move the snake
    P / ESC          - Pause / Resume
    R                - Restart after game over
    Q                - Quit
"""

import random
import sys

import pygame

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

CELL_SIZE = 25
GRID_WIDTH = 28
GRID_HEIGHT = 22
HEADER_HEIGHT = 40

SCREEN_WIDTH = CELL_SIZE * GRID_WIDTH
SCREEN_HEIGHT = CELL_SIZE * GRID_HEIGHT + HEADER_HEIGHT

FPS = 10

# Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
DARK_GREEN = (0, 128, 0)
GREEN = (0, 200, 0)
LIGHT_GREEN = (144, 238, 144)
RED = (220, 50, 50)
DARK_RED = (180, 30, 30)
GREY = (40, 40, 40)
DARK_GREY = (25, 25, 25)
BORDER_COLOR = (60, 60, 60)
HEADER_BG = (30, 30, 30)
GOLD = (255, 215, 0)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

DIRECTION_KEYS = {
    pygame.K_UP: UP,
    pygame.K_DOWN: DOWN,
    pygame.K_LEFT: LEFT,
    pygame.K_RIGHT: RIGHT,
    pygame.K_w: UP,
    pygame.K_s: DOWN,
    pygame.K_a: LEFT,
    pygame.K_d: RIGHT,
}


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------


def draw_rounded_rect(surface, color, rect, radius=6):
    """Draw a rectangle with rounded corners."""
    pygame.draw.rect(surface, color, rect, border_radius=radius)


def draw_cell(surface, x, y, color, border_color=None, radius=4):
    """Draw a single grid cell with optional border."""
    rect = pygame.Rect(
        x * CELL_SIZE + 1,
        y * CELL_SIZE + HEADER_HEIGHT + 1,
        CELL_SIZE - 2,
        CELL_SIZE - 2,
    )
    draw_rounded_rect(surface, color, rect, radius)
    if border_color:
        pygame.draw.rect(surface, border_color, rect, width=1, border_radius=radius)


# ---------------------------------------------------------------------------
# Game classes
# ---------------------------------------------------------------------------


class Snake:
    """Represents the snake."""

    def __init__(self):
        self.reset()

    def reset(self):
        cx, cy = GRID_WIDTH // 2, GRID_HEIGHT // 2
        self.body = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = RIGHT
        self.grow = False

    @property
    def head(self):
        return self.body[0]

    def set_direction(self, new_dir):
        opposite = (-self.direction[0], -self.direction[1])
        if new_dir != opposite:
            self.direction = new_dir

    def move(self):
        hx, hy = self.head
        dx, dy = self.direction
        new_head = (hx + dx, hy + dy)
        self.body.insert(0, new_head)
        if not self.grow:
            self.body.pop()
        self.grow = False

    def check_collision(self):
        hx, hy = self.head
        if hx < 0 or hx >= GRID_WIDTH or hy < 0 or hy >= GRID_HEIGHT:
            return True
        if self.head in self.body[1:]:
            return True
        return False

    def draw(self, surface):
        for i, (x, y) in enumerate(self.body):
            if i == 0:
                draw_cell(surface, x, y, GREEN, DARK_GREEN)
            else:
                shade = max(0, 200 - i * 3)
                color = (0, shade, 0)
                draw_cell(surface, x, y, color, DARK_GREEN)


class Food:
    """Represents the food item."""

    def __init__(self):
        self.position = (0, 0)
        self.animation_tick = 0

    def spawn(self, snake_body):
        while True:
            pos = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if pos not in snake_body:
                self.position = pos
                break

    def draw(self, surface):
        self.animation_tick += 1
        pulse = abs((self.animation_tick % 20) - 10) / 10.0
        r = int(220 + 35 * pulse)
        g = int(50 + 20 * pulse)
        color = (min(r, 255), g, 50)
        draw_cell(surface, self.position[0], self.position[1], color, DARK_RED)


class Game:
    """Main game controller."""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.SysFont("arial", 48, bold=True)
        self.font_medium = pygame.font.SysFont("arial", 24)
        self.font_small = pygame.font.SysFont("arial", 18)
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.high_score = 0
        self.state = "ready"  # ready | playing | paused | game_over
        self.food.spawn(self.snake.body)

    def reset(self):
        self.snake.reset()
        self.score = 0
        self.state = "ready"
        self.food.spawn(self.snake.body)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    return False

                if self.state == "game_over":
                    if event.key == pygame.K_r:
                        self.reset()
                    continue

                if self.state == "ready":
                    if event.key in DIRECTION_KEYS:
                        self.snake.set_direction(DIRECTION_KEYS[event.key])
                        self.state = "playing"
                    continue

                if event.key in (pygame.K_p, pygame.K_ESCAPE):
                    self.state = "paused" if self.state == "playing" else "playing"
                    continue

                if self.state == "playing" and event.key in DIRECTION_KEYS:
                    self.snake.set_direction(DIRECTION_KEYS[event.key])
        return True

    def update(self):
        if self.state != "playing":
            return

        self.snake.move()

        if self.snake.check_collision():
            self.state = "game_over"
            if self.score > self.high_score:
                self.high_score = self.score
            return

        if self.snake.head == self.food.position:
            self.snake.grow = True
            self.score += 10
            self.food.spawn(self.snake.body)

    def draw_grid(self):
        for x in range(GRID_WIDTH):
            for y in range(GRID_HEIGHT):
                color = GREY if (x + y) % 2 == 0 else DARK_GREY
                rect = pygame.Rect(
                    x * CELL_SIZE,
                    y * CELL_SIZE + HEADER_HEIGHT,
                    CELL_SIZE,
                    CELL_SIZE,
                )
                pygame.draw.rect(self.screen, color, rect)

    def draw_header(self):
        pygame.draw.rect(
            self.screen, HEADER_BG, (0, 0, SCREEN_WIDTH, HEADER_HEIGHT)
        )
        pygame.draw.line(
            self.screen, BORDER_COLOR, (0, HEADER_HEIGHT), (SCREEN_WIDTH, HEADER_HEIGHT)
        )

        score_text = self.font_small.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (15, 10))

        high_text = self.font_small.render(
            f"Best: {self.high_score}", True, GOLD
        )
        self.screen.blit(high_text, (SCREEN_WIDTH - high_text.get_width() - 15, 10))

        length_text = self.font_small.render(
            f"Length: {len(self.snake.body)}", True, LIGHT_GREEN
        )
        self.screen.blit(
            length_text,
            (SCREEN_WIDTH // 2 - length_text.get_width() // 2, 10),
        )

    def draw_overlay(self, title, subtitle, title_color=WHITE):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))

        title_surf = self.font_large.render(title, True, title_color)
        sub_surf = self.font_medium.render(subtitle, True, WHITE)
        self.screen.blit(
            title_surf,
            (SCREEN_WIDTH // 2 - title_surf.get_width() // 2, SCREEN_HEIGHT // 2 - 50),
        )
        self.screen.blit(
            sub_surf,
            (SCREEN_WIDTH // 2 - sub_surf.get_width() // 2, SCREEN_HEIGHT // 2 + 10),
        )

    def draw(self):
        self.screen.fill(BLACK)
        self.draw_grid()
        self.snake.draw(self.screen)
        self.food.draw(self.screen)
        self.draw_header()

        if self.state == "ready":
            self.draw_overlay("SNAKE", "Press an arrow key to start", GREEN)
        elif self.state == "paused":
            self.draw_overlay("PAUSED", "Press P or ESC to resume")
        elif self.state == "game_over":
            self.draw_overlay(
                "GAME OVER", f"Score: {self.score}  |  Press R to restart", RED
            )

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    Game().run()
