import pygame
from constants import *
from logger import log_state
from player import *

def main():
    print("Starting Asteroids with pygame version: " + pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # initialize pygame
    pygame.init()

    ## display GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    clock = pygame.time.Clock()
    dt = 0

    # create two groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    Player.containers = (updatable, drawable)

    # initialize player in the middle of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

        # fill screen with black color
        screen.fill("black")

        # player.update(dt)
        updatable.update(dt)

        # draw player in screen
        #player.draw(screen)

        for object in drawable:
            object.draw(screen)

        # refresh screen
        pygame.display.flip()

        # 60 FPS - tick pauses game for 1/60th of a second,
        # also returns the amount of time that has passed since the last time it was called: the delta time 
        dt = clock.tick(60)/1000




if __name__ == "__main__":
    main()
