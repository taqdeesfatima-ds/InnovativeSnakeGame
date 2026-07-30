import pygame
import random
from settings import *

class PowerUp:

    def __init__(self):
        self.active = False
        self.random_position()

    def random_position(self):
        self.x = random.randint(0, COLS - 1)
        self.y = random.randint(0, ROWS - 1)

    def spawn(self):
        self.active = True
        self.random_position()

    def hide(self):
        self.active = False

    def draw(self, screen):
        if self.active:
            pygame.draw.rect(
                screen,
                YELLOW,
                (
                    self.x * CELL_SIZE,
                    self.y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )
            )

    def collision(self, position):
        return self.active and position == (self.x, self.y)