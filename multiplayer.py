import pygame
import random

from settings import *

class MultiPlayer:

    def __init__(self):

        self.reset()

    def reset(self):

        self.snake1 = [(10,10),(9,10),(8,10)]
        self.snake2 = [(20,20),(21,20),(22,20)]

        self.dir1 = (1,0)
        self.dir2 = (-1,0)

        self.food = self.new_food()

        self.score1 = 0
        self.score2 = 0

        self.game_over = False
        self.winner = ""


    def new_food(self):

        while True:

            x = random.randint(0,COLS-1)
            y = random.randint(0,ROWS-1)

            if (x,y) not in self.snake1 and (x,y) not in self.snake2:
                return (x,y)

    def move_snake(self,snake,direction):

        head = snake[0]

        x = (head[0]+direction[0]) % COLS
        y = (head[1]+direction[1]) % ROWS

        snake.insert(0,(x,y))

        return snake.pop()
    def update(self):

        if self.game_over:
            return

        # Move snakes
        self.move_snake(self.snake1, self.dir1)
        self.move_snake(self.snake2, self.dir2)

        # Food collision - Snake 1
        if self.snake1[0] == self.food:

            self.score1 += 10

            tail = self.snake1[-1]
            self.snake1.append(tail)

            self.food = self.new_food()

        # Food collision - Snake 2
        if self.snake2[0] == self.food:

            self.score2 += 10

            tail = self.snake2[-1]
            self.snake2.append(tail)

            self.food = self.new_food()

        # Self collision
        # Player 1 loses

        if self.snake1[0] in self.snake1[1:] or self.snake1[0] in self.snake2:

           self.game_over = True
           self.winner = "PLAYER 2 WINS!"


        # Player 2 loses

        elif self.snake2[0] in self.snake2[1:] or self.snake2[0] in self.snake1:

            self.game_over = True
            self.winner = "PLAYER 1 WINS!"


    def change_direction(self, player, dx, dy):

        if player == 1:

            if (dx, dy) != (-self.dir1[0], -self.dir1[1]):
                self.dir1 = (dx, dy)

        elif player == 2:

            if (dx, dy) != (-self.dir2[0], -self.dir2[1]):
                self.dir2 = (dx, dy)


    def draw(self, screen):

        screen.fill(BLACK)

        # Food
        pygame.draw.rect(
            screen,
            RED,
            (
                self.food[0] * CELL_SIZE,
                self.food[1] * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
        )

        # Snake 1
        for x, y in self.snake1:

            pygame.draw.rect(
                screen,
                GREEN,
                (
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )
            )

        # Snake 2
        for x, y in self.snake2:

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

        font = pygame.font.SysFont("Arial", 24)

        s1 = font.render(
            f"P1 : {self.score1}",
            True,
            WHITE
        )

        s2 = font.render(
            f"P2 : {self.score2}",
            True,
            WHITE
        )

        screen.blit(s1, (10, 10))
        screen.blit(s2, (10, 40))

        if self.game_over:

            big = pygame.font.SysFont("Arial", 40)

            txt = big.render(
                self.winner,
                True,
                YELLOW
            )

            small = pygame.font.SysFont("Arial", 28)
 
            restart = small.render(
                 "Press R to Restart",
                 True,
                 WHITE
            )

            screen.blit(
            restart,
            (
                WIDTH//2 - restart.get_width()//2,
                HEIGHT//2 + 60
            )
            )
            screen.blit(
                txt,
                (
                    WIDTH // 2 - txt.get_width() // 2,
                    HEIGHT // 2
                )
            )