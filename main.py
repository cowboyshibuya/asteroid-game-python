import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # add a new click to calculate fps
    clock = pygame.time.Clock()
    # The Greek letter delta (Δ) is often used to represent a change in a value in mathematics.
    # In game development, we use "delta time" to represent the amount of time that has passed since the last frame was drawn.
    # This value is useful to decouple the game's speed from the speed it's being drawn to the screen.
    dt = 0 # delta time
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    #Player.containers = (group_a, group_b)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    field = AsteroidField()
    player = Player(x, y)

    while True:
        dt = clock.tick(60) / 1000 # convert from milliseconds -> seconds
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            # pause the game loop until 1/60th of a second has passed
            print(dt)
        updatable.update(dt)
        screen.fill("black")

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_split")
                    asteroid.split()
                    shot.kill()

        for p in drawable:
            p.draw(screen)
        #player.draw(screen)
        pygame.display.flip()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)


if __name__ == "__main__":
    main()
