class GameStats:
    def __init__(self, AlienInvasion):
        self.settings = AlienInvasion.settings
        self.reset_stats()

    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0