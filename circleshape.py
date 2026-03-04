import pygame
from pygame.version import PygameVersion

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass
        #pygame.draw.polygon(screen, "white", self.triangle())

    def update(self, dt):
        # must override
        pass

    # check if two objects collides
    def collides_with(self, other):
        # create two vector2 objects
        distance = self.position.distance_to(other.position)
        return distance <= self.radius + other.radius
