"""
Cat Hand Game - Pygame Version
A simple cat paw clicker game built with Pygame.
"""

import pygame
import sys
import math
import os

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 500
FPS = 60
BG_COLOR = (245, 222, 179)  # Wheat
PAW_COLOR = (255, 183, 120)  # Soft orange (cat paw)
PAW_PAD_COLOR = (255, 140, 90)  # Darker orange (paw pads)
TEXT_COLOR = (80, 50, 30)  # Dark brown
TITLE_COLOR = (139, 69, 19)  # Saddle brown
CLICK_PARTICLE_COLORS = [
    (255, 215, 0),   # Gold
    (255, 165, 0),   # Orange
    (255, 105, 180), # Hot pink
    (255, 255, 100), # Light yellow
]


class Particle:
    """A simple particle for click effects."""

    def __init__(self, x, y):
        import random
        self.x = x
        self.y = y
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2, 6)
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.lifetime = random.randint(20, 40)
        self.max_lifetime = self.lifetime
        self.size = random.randint(3, 8)
        self.color = random.choice(CLICK_PARTICLE_COLORS)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.1  # Gravity
        self.lifetime -= 1

    def draw(self, surface):
        alpha = max(0, self.lifetime / self.max_lifetime)
        size = max(1, int(self.size * alpha))
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), size)

    @property
    def alive(self):
        return self.lifetime > 0


class CatPaw:
    """The clickable cat paw."""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.base_radius = 70
        self.radius = self.base_radius
        self.scale = 1.0
        self.target_scale = 1.0
        self.click_animation = 0

    def draw(self, surface):
        r = int(self.base_radius * self.scale)

        # Main paw (big pad)
        pygame.draw.circle(surface, PAW_COLOR, (self.x, self.y), r)
        pygame.draw.circle(surface, PAW_PAD_COLOR, (self.x, self.y), int(r * 0.7))

        # Toe beans (small pads)
        toe_positions = [
            (-0.5, -0.85),
            (0.0, -1.05),
            (0.5, -0.85),
            (0.75, -0.4),
        ]
        for tx, ty in toe_positions:
            toe_x = self.x + int(tx * r)
            toe_y = self.y + int(ty * r)
            toe_r = int(r * 0.25)
            pygame.draw.circle(surface, PAW_COLOR, (toe_x, toe_y), toe_r)
            pygame.draw.circle(surface, PAW_PAD_COLOR, (toe_x, toe_y), int(toe_r * 0.7))

    def update(self):
        # Smooth scale animation
        if self.click_animation > 0:
            self.click_animation -= 1
            progress = self.click_animation / 10.0
            self.scale = 1.0 + 0.15 * math.sin(progress * math.pi)
        else:
            self.scale = 1.0

    def click(self):
        self.click_animation = 10

    def contains_point(self, px, py):
        dist = math.sqrt((px - self.x) ** 2 + (py - self.y) ** 2)
        return dist <= self.base_radius * 1.2


class Game:
    """Main game class."""

    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Cat Hand - Pygame Edition")
        self.clock = pygame.time.Clock()
        self.score = 0
        self.paw = CatPaw(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30)
        self.particles = []
        self.font_large = pygame.font.SysFont("Arial", 48, bold=True)
        self.font_medium = pygame.font.SysFont("Arial", 28)
        self.font_small = pygame.font.SysFont("Arial", 18)
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    mx, my = event.pos
                    if self.paw.contains_point(mx, my):
                        self.score += 1
                        self.paw.click()
                        # Spawn particles
                        for _ in range(12):
                            self.particles.append(Particle(mx, my))

    def update(self):
        self.paw.update()
        self.particles = [p for p in self.particles if p.alive]
        for p in self.particles:
            p.update()

    def draw(self):
        self.screen.fill(BG_COLOR)

        # Title
        title_surface = self.font_large.render("Cat Hand", True, TITLE_COLOR)
        title_rect = title_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=20)
        self.screen.blit(title_surface, title_rect)

        # Score
        score_text = f"Score: {self.score}"
        score_surface = self.font_medium.render(score_text, True, TEXT_COLOR)
        score_rect = score_surface.get_rect(centerx=SCREEN_WIDTH // 2, y=80)
        self.screen.blit(score_surface, score_rect)

        # Draw paw
        self.paw.draw(self.screen)

        # Draw particles
        for p in self.particles:
            p.draw(self.screen)

        # Instructions
        hint_text = "Click the paw!"
        hint_surface = self.font_small.render(hint_text, True, TEXT_COLOR)
        hint_rect = hint_surface.get_rect(
            centerx=SCREEN_WIDTH // 2, y=SCREEN_HEIGHT - 40
        )
        self.screen.blit(hint_surface, hint_rect)

        # FPS counter
        fps_text = f"FPS: {int(self.clock.get_fps())}"
        fps_surface = self.font_small.render(fps_text, True, TEXT_COLOR)
        self.screen.blit(fps_surface, (10, 10))

        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
