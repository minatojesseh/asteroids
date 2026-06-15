from circleshape import CircleShape
import pygame
from constants import SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self, x: float, y: float, shot_radius: float = SHOT_RADIUS) -> None:
        super().__init__(x, y, shot_radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt