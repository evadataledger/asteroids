import random
from logger import log_event
from constants import ASTEROID_MIN_RADIUS
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # this asteroid is always destroyed
        self.kill()

        # small asteroid: no splitting
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # log the split event
        log_event("asteroid_split")

        # random split angle
        angle = random.uniform(20, 50)

        # new movement directions
        velocity_1 = self.velocity.rotate(angle)
        velocity_2 = self.velocity.rotate(-angle)

        # new radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # create two new asteroids at the same position
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)

        # make them faster
        asteroid_1.velocity = velocity_1 * 1.2
        asteroid_2.velocity = velocity_2 * 1.2
