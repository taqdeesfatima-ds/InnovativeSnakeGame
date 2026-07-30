class AICoach:

    def __init__(self):

        self.message = "Welcome! Eat food to grow."

    def update(self, score, level):

        if score < 30:

            self.message = "Collect more food to increase your score."

        elif score < 60:

            self.message = "Avoid obstacles carefully."

        elif level == 2:

            self.message = "Snake is getting faster. Stay focused."

        elif level == 3:

            self.message = "Final Level! One mistake can end the game."

        else:

            self.message = "Excellent! Keep playing."

    def get_message(self):

        return self.message