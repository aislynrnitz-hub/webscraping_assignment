class team_season:

    def __init__(self, name, year, wins, losses, otl, winpct, gf, ga):

        self.name = name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.otl = otl
        self.winpct = winpct
        self.gf = gf
        self.ga = ga


    def goaldifferential(self):
        return int(self.gf) - int(self.ga)

    def winningrecord(self):
        if self.wins > self.losses:
            return True
        else:
            return False

    def convert_to_dict(self):
        return {
            "name": self.name,
            "year": self.year,
            "wins": self.wins,
            "losses": self.losses,
            "otl": self.otl,
            "winpercentage": self.winpct,
            "goalsfor": self.gf,
            "goalsagainst": self.ga
        }
