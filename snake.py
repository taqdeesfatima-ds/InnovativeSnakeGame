import pygame
from settings import *

class Snake:

    def __init__(self):

        self.reset()

    def reset(self):

        self.body = [
            (10, 10),
            (9, 10),
            (8, 10)
        ]

        self.direction = (1, 0)

        self.grow = False

        self.color = GREEN

    def move(self):

        head_x, head_y = self.body[0]

        dx, dy = self.direction

        new_head = (head_x + dx, head_y + dy)

        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def draw(self, screen):

        for x, y in self.body:

            pygame.draw.rect(
                screen,
                self.color,
                (
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )
            )

    def change_direction(self, dx, dy):

        if (dx, dy) != (-self.direction[0], -self.direction[1]):
            self.direction = (dx, dy)

    def grow_snake(self):

        self.grow = True

    def check_self_collision(self):

        return self.body[0] in self.body[1:]

    def set_color(self, color):

        self.color = color