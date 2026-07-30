import pygame
from settings import *

class Menu:

    def __init__(self):
        self.title_font = pygame.font.SysFont("Arial", 50, True)
        self.font = pygame.font.SysFont("Arial", 30)

    def draw(self, screen):

        screen.fill((30, 30, 30))

        title = self.title_font.render("Snake Game", True, GREEN)
        p1 = self.font.render("Press 1 - Single Player", True, WHITE)
        p2 = self.font.render("Press 2 - Multiplayer", True, WHITE)
        esc = self.font.render("Press ESC - Exit", True, RED)

        screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
        screen.blit(p1, (WIDTH//2 - p1.get_width()//2, 220))
        screen.blit(p2, (WIDTH//2 - p2.get_width()//2, 270))
        screen.blit(esc, (WIDTH//2 - esc.get_width()//2, 320))