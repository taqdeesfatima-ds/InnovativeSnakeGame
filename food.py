import pygame
import random

from settings import *

class Food:

    def __init__(self):

        self.random_position()

    def random_position(self):

        self.x = random.randint(0, COLS - 1)
        self.y = random.randint(0, ROWS - 1)

    def draw(self, screen):

        pygame.draw.rect(

            screen,

            RED,

            (
                self.x * CELL_SIZE,
                self.y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

        )