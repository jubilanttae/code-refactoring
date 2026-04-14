class TennisGame3:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, name):
        if name == self.player1_name:
            self.player1_points += 1
        elif name == self.player2_name:
            self.player2_points += 1


    def score(self):
        if (self.player1_points < 4 and self.player2_points < 4) and (self.player1_points + self.player2_points < 6):
            points = ["Love", "Fifteen", "Thirty", "Forty"]
            score = points[self.player1_points]
            return score + "-All" if (self.player1_points == self.player2_points) else score + "-" + points[self.player2_points]
        else:
            if self.player1_points == self.player2_points:
                return "Deuce"
            player = self.player1_name if self.player1_points > self.player2_points else self.player2_name
            return (
                "Advantage " + player
                if (abs(self.player1_points - self.player2_points) == 1)
                else "Win for " + player
            )

# unified variable names