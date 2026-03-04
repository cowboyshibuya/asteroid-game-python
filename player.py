from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_SHOOT_SPEED, PLAYER_SPEED, PLAYER_TURN_SPEED, SHOT_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS
import pygame

from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        # must override
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.cooldown -= dt
        keys = pygame.key.get_pressed()
        if keys[pygame.K_q]: # q key (azerty keyboard)
            self.rotate(-dt)
        if keys[pygame.K_d]: # d key
            self.rotate(dt)
        if keys[pygame.K_z]: # d key
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.cooldown > 0:
               return
            self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
            self.shoot()

    def move(self, dt):
        pos = pygame.Vector2(0, 1)
        rotated_vector = pos.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    # create a new shoot at the current player position
    def shoot(self):
        shot = Shot(self.position, self.position, SHOT_RADIUS)
        shot.velocity = pygame.Vector2(0, 1)
        shot_vel = shot.velocity
        shot_rotated = shot_vel.rotate(self.rotation)
        shot_moved = shot_rotated * PLAYER_SHOOT_SPEED
        shot.velocity = shot_moved
