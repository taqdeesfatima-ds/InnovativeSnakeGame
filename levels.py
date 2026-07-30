from settings import *

class Levels:

    def __init__(self):

        self.level = 1
        self.background = BLACK
        self.speed = FPS

    def update(self, score):

        if score < LEVEL2_SCORE:

            self.level = 1
            self.background = BLACK
            self.speed = 10

        elif score < LEVEL3_SCORE:

            self.level = 2
            self.background = (20, 40, 80)
            self.speed = 15

        else:

            self.level = 3
            self.background = (80, 20, 20)
            self.speed = 20