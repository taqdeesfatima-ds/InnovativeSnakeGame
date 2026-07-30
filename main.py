import pygame
import sys
import random

from settings import *
from snake import Snake
from food import Food
from obstacle import Obstacle
from powerups import PowerUp
from levels import Levels
from ai_coach import AICoach
from multiplayer import MultiPlayer
from menu import Menu

pygame.init()

# =========================
# WINDOW
# =========================

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Innovative Snake Game")

clock = pygame.time.Clock()

# =========================
# FONTS
# =========================

font = pygame.font.SysFont("Arial", 24)
small_font = pygame.font.SysFont("Arial", 18)
big_font = pygame.font.SysFont("Arial", 48)

# =========================
# GAME OBJECTS
# =========================

snake = Snake()
food = Food()
obstacle = Obstacle()
powerup = PowerUp()

levels = Levels()
coach = AICoach()

menu = Menu()
multiplayer = MultiPlayer()

# =========================
# GAME VARIABLES
# =========================

score = 0
high_score = 0

game_over = False

MENU = 0
SINGLE = 1
MULTI = 2

game_state = MENU

running = True

# =========================
# FUNCTIONS
# =========================

def draw_text(text, font, color, x, y):

    image = font.render(text, True, color)
    screen.blit(image, (x, y))


def reset_game():

    global score
    global game_over

    snake.reset()

    food.random_position()

    obstacle.create_obstacles()

    powerup.hide()

    score = 0

    game_over = False


# =========================
# MAIN LOOP
# =========================

while running:

    # =========================
    # EVENTS
    # =========================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            # ---------------------
            # MENU
            # ---------------------

            if game_state == MENU:

                if event.key == pygame.K_1:

                    reset_game()

                    game_state = SINGLE

                elif event.key == pygame.K_2:

                    game_state = MULTI

                elif event.key == pygame.K_ESCAPE:

                    running = False

            # ---------------------
            # GAME OVER
            # ---------------------

            elif game_over:

                if event.key == pygame.K_r:

                    reset_game()

                elif event.key == pygame.K_m:

                    game_state = MENU

                    game_over = False

            # ---------------------
            # SINGLE PLAYER CONTROLS
            # ---------------------

            elif game_state == SINGLE:

                if event.key == pygame.K_UP:
                    snake.change_direction(0, -1)

                elif event.key == pygame.K_DOWN:
                    snake.change_direction(0, 1)

                elif event.key == pygame.K_LEFT:
                    snake.change_direction(-1, 0)

                elif event.key == pygame.K_RIGHT:
                    snake.change_direction(1, 0)

                            # ---------------------
            # MULTIPLAYER CONTROLS
            # ---------------------

            elif game_state == MULTI:

                # Player 1 (Arrow Keys)

                 # Restart Multiplayer
                if multiplayer.game_over:

                    if event.key == pygame.K_r:
                        multiplayer.reset()

                    elif event.key == pygame.K_m:
                        game_state = MENU

                if event.key == pygame.K_UP:
                    multiplayer.change_direction(1, 0, -1)

                elif event.key == pygame.K_DOWN:
                    multiplayer.change_direction(1, 0, 1)

                elif event.key == pygame.K_LEFT:
                    multiplayer.change_direction(1, -1, 0)

                elif event.key == pygame.K_RIGHT:
                    multiplayer.change_direction(1, 1, 0)

                # Player 2 (WASD)

                elif event.key == pygame.K_w:
                    multiplayer.change_direction(2, 0, -1)

                elif event.key == pygame.K_s:
                    multiplayer.change_direction(2, 0, 1)

                elif event.key == pygame.K_a:
                    multiplayer.change_direction(2, -1, 0)

                elif event.key == pygame.K_d:
                    multiplayer.change_direction(2, 1, 0)

    # =========================
    # MENU SCREEN
    # =========================

    if game_state == MENU:

        menu.draw(screen)

        pygame.display.update()

        clock.tick(60)

        continue


    # =========================
    # SINGLE PLAYER
    # =========================

    if game_state == SINGLE and not game_over:

        snake.move()

        head_x, head_y = snake.body[0]

        # ---------------------
        # WALL WRAP
        # ---------------------

        if head_x >= COLS:
            head_x = 0

        elif head_x < 0:
            head_x = COLS - 1

        if head_y >= ROWS:
            head_y = 0

        elif head_y < 0:
            head_y = ROWS - 1

        snake.body[0] = (head_x, head_y)

        head = snake.body[0]

        # ---------------------
        # FOOD COLLISION
        # ---------------------

        if head == (food.x, food.y):

            score += 10

            snake.grow_snake()

            food.random_position()

            if random.randint(1, 4) == 1:
                powerup.spawn()


        # ---------------------
        # POWER-UP
        # ---------------------

        if powerup.collision(head):

            score += 20

            snake.grow_snake()

            powerup.hide()


        # ---------------------
        # SELF COLLISION
        # ---------------------

        if snake.check_self_collision():

            game_over = True


        # ---------------------
        # OBSTACLE COLLISION
        # ---------------------

        if obstacle.collision(head):

            game_over = True


        # ---------------------
        # HIGH SCORE
        # ---------------------

        if score > high_score:

            high_score = score


        # ---------------------
        # LEVEL SYSTEM
        # ---------------------

        levels.update(score)


        # ---------------------
        # AI COACH
        # ---------------------

        coach.update(score, levels.level)


    # =========================
    # MULTIPLAYER
    # =========================

    elif game_state == MULTI:

         multiplayer.update()

         multiplayer.draw(screen)

         pygame.display.flip()

         clock.tick(10)

         continue
    # =========================
    # DRAW SCREEN
    # =========================

    screen.fill(levels.background)

    obstacle.draw(screen)
    food.draw(screen)
    powerup.draw(screen)
    snake.draw(screen)

    # =========================
    # HUD
    # =========================

    draw_text(
        f"Score : {score}",
        font,
        WHITE,
        10,
        10
    )

    draw_text(
        f"High Score : {high_score}",
        font,
        YELLOW,
        10,
        40
    )

    draw_text(
        f"Level : {levels.level}",
        font,
        GREEN,
        10,
        70
    )

    draw_text(
        coach.get_message(),
        small_font,
        WHITE,
        10,
        HEIGHT - 30
    )

    # =========================
    # GAME OVER
    # =========================

    if game_over:

        over = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        restart = font.render(
            "Press R to Restart",
            True,
            WHITE
        )

        menu_text = font.render(
            "Press M for Menu",
            True,
            WHITE
        )

        screen.blit(
            over,
            (
                WIDTH//2 - over.get_width()//2,
                HEIGHT//2 - 80
            )
        )

        screen.blit(
            restart,
            (
                WIDTH//2 - restart.get_width()//2,
                HEIGHT//2
            )
        )

        screen.blit(
            menu_text,
            (
                WIDTH//2 - menu_text.get_width()//2,
                HEIGHT//2 + 40
            )
        )

    # =========================
    # UPDATE SCREEN
    # =========================

    pygame.display.flip()

    clock.tick(levels.speed)

# =========================
# EXIT GAME
# =========================

pygame.quit()
sys.exit()