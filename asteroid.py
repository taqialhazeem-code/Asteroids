import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH


class Asteroid(CircleShape):
    containers = ()

    def split(self):
        import random
        from constants import ASTEROID_MIN_RADIUS
        from logger import log_event

        # Always kill this asteroid
        self.kill()

        # If this is a small asteroid, do not split
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        # Calculate new radius for smaller asteroids
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Pick a random angle between 20 and 50 degrees
        angle = random.uniform(20, 50)

        # Create two new velocity vectors, rotated in opposite directions
        v1 = self.velocity.rotate(angle) * 1.2
        v2 = self.velocity.rotate(-angle) * 1.2

        # Create two new asteroids at the same position
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = v1
        a2.velocity = v2

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(
            surface,
            (255, 255, 255),  # white
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt
