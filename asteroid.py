import random

import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def split(self):
        self.kill()
        # we were small - we're dead
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        # we were bigger - so we will split
        angle = random.uniform(20,50)
        new_vel = self.velocity.rotate(angle)
        neg_vel = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a1.velocity = new_vel * 1.2
        a2 = Asteroid(self.position.x, self.position.y, new_radius)
        a2.velocity = neg_vel * 1.2



    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt