import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.surface) -> None:
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        # Immediately kill the current asteroid
        self.kill()
        
        # If it's a small asteroid, we are done
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        # Otherwise, log the event and prepare to spawn smaller ones
        log_event("asteroid_split")
        
        # Generate a random angel between 20 and 50 degrees
        random_angle = random.uniform(20, 50)

        # Rotate the current velocity vectore to find the new directions
        vector1 = self.velocity.rotate(random_angle)
        vector2 = self.velocity.rotate(random_angle)

        # Calculate the smaller radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two new smaller asteroids at the current position
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Assign the new velocities, scaling them up by 1.2 to speed them up
        asteroid1.velocity = vector1 * 1.2
        asteroid2.velocity = vector2 * 1.2

