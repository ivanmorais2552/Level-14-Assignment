
class TeamSeason:
    def __init__(self, team_name, year, wins, losses, overtime_losses,
                 win_percentage, goals_for, goals_against):

        self.team_name = team_name
        self.year = int(year)
        self.wins = int(wins)
        self.losses = int(losses)
        self.overtime_losses = int(overtime_losses)
        self.win_percentage = float(win_percentage)
        self.goals_for = int(goals_for)
        self.goals_against = int(goals_against)

    def calculate_goal_diff(self):
        return self.goals_for - self.goals_against

    def has_winning_record(self):
        return self.win_percentage > 0.5

    def to_dict(self):
        team_dict = {
            'teamName': self.team_name,
            'year': self.year,
            'wins': self.wins,
            'losses': self.losses,
            'overtimeLosses': self.overtime_losses,
            'winPercentage': self.win_percentage,
            'goalsFor': self.goals_for,
            'goalsAgainst': self.goals_against,
        }
        return team_dict
