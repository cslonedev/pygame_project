import pygame.font
import pygame


class Scoreboard:

    def __init__(self, AlienInvasion):
        self.screen = AlienInvasion.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = AlienInvasion.settings
        self.stats = AlienInvasion.stats

        # font settings for scoring information
        self.text_color = (230, 230, 230)
        self.font = pygame.font.SysFont(None, 32)

        # remaining lives ship icon
        self.ship_icon = pygame.image.load(
            "images/trumphead.bmp").convert_alpha()
        self.ship_icon = pygame.transform.scale(self.ship_icon, (60, 60))

        # prepare the initial score image.
        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_lives()

    def prep_lives(self):
        lives_str = str(f"x{self.stats.ships_left}")
        self.lives_image = self.font.render(
            lives_str, True, self.text_color, self.settings.black_bg)
        self.lives_rect = self.lives_image.get_rect()
        self.lives_rect.right = self.screen_rect.right
        self.lives_rect.bottom = self.screen_rect.bottom
        # ship icon
        self.ship_icon_rect = self.ship_icon.get_rect()
        self.ship_icon_rect.right = self.lives_rect.left + 10
        self.ship_icon_rect.centery = self.lives_rect.centery

    def prep_level(self):
        level_str = str(f"Level: {self.stats.level}")
        self.level_image = self.font.render(
            level_str, True, self.text_color, self.settings.black_bg)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.left = self.screen_rect.left
        self.level_rect.top = self.screen_rect.top

    def prep_high_score(self):
        """ Turn the high score into a rendered image """
        high_score = round(self.stats.high_score, -1)
        high_score_str = f"High Score: {high_score:,}"
        self.high_score_image = self.font.render(
            high_score_str, True, self.text_color, self.settings.black_bg)

        # display score at the center-top of the screen
        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = self.score_rect.top

    def prep_score(self):
        rounded_score = round(self.stats.score, -1)
        score_str = f"Score: {rounded_score:,}"
        self.score_image = self.font.render(
            score_str, True, self.text_color, self.settings.black_bg)
        # display score at tht etop right of the screen
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right
        self.score_rect.top = self.screen_rect.top

    def check_high_score(self):
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()
            self.stats.save_high_score()

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.lives_image, self.lives_rect)
        self.screen.blit(self.ship_icon, self.ship_icon_rect)
