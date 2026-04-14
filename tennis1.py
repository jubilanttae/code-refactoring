class TennisGame1:
    score_names = {
        0: "Love",
        1: "Fifteen",
        2: "Thirty",
        3: "Forty",
    }

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_points += 1
        elif player_name == self.player2_name:
            self.player2_points += 1

    def equal_score(self):
        return {
            0: "Love-All",
            1: "Fifteen-All",
            2: "Thirty-All",
        }.get(self.player1_points, "Deuce")

    def endgame_score(self):
        point_diff = self.player1_points - self.player2_points
        if point_diff == 1:
            return "Advantage player1"
        elif point_diff == -1:
            return "Advantage player2"
        elif point_diff >= 2:
            return "Win for player1"
        else:
            return "Win for player2"


    def score(self):
        if self.player1_points == self.player2_points:
            return self.equal_score()
        elif self.player1_points >= 4 or self.player2_points >= 4:
            return self.endgame_score()
        else:
            return f"{self.score_names[self.player1_points]}-{self.score_names[self.player2_points]}"


# changed p1points to player1_points (as well as p2)
# defined equal_score and endgame_score
# not using hardcoded player names
# cleaned up the score method