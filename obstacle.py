import pygame
import random
from settings import *

class Obstacle:

    def __init__(self):

        self.blocks = []

        self.create_obstacles()

    def create_obstacles(self):

        self.blocks.clear()

        for i in range(OBSTACLE_COUNT):

            x = random.randint(3, COLS - 3)
            y = random.randint(3, ROWS - 3)

            self.blocks.append((x, y))

    def draw(self, screen):

        for x, y in self.blocks:

            pygame.draw.rect(

                screen,

                BLUE,

                (
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

            )

    def collision(self, position):

        return position in self.blocks