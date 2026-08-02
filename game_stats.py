import json


class GameStats:
    def __init__(self, AlienInvasion):
        self.settings = AlienInvasion.settings
        self.reset_stats()
        self.high_score = self._load_high_score()

    def _load_high_score(self):
        try:
            with open("high_score.json", "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return 0

    def save_high_score(self):
        with open("high_score.json", "w") as f:
            json.dump(self.high_score, f)


    def reset_stats(self):
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
