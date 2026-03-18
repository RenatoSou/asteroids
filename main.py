import pygame
from constants import *
from logger import log_state

def main():
    print("Starting Asteroids with pygame version: " + pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # initialize pygame
    pygame.init()

    ## display GUI window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    while True:
        log_state()
        for event in pygame.event.get():
            pass

        # fill screen with black color
        screen.fill("black")

        # refresh screen
        pygame.display.flip()

        







if __name__ == "__main__":
    main()
