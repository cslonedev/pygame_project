import pygame


class Settings:
    def __init__(self):
        """ initialize game settings. """
        self.screen_width = 800
        self.screen_height = 600
        self.white_bg = (230, 230, 230)
        self.black_bg = (0, 0, 0)
        self.is_fullscreen = False

       # ship settings.
        self.ship_speed = 5.0
        self.ship_limit = 3

        # bullet settings
        self.bullet_speed = 3.0
        self.bullet_width = 300
        self.bullet_height = 15
        self.bullet_color = (230, 0, 0)
        self.bullets_allowed = 4
        self.shot_delay = 150

        # Alien Settings
        self.alien_speed = 1.5
        self.fleet_drop_speed = 15
        # fleet_direction of 1 represents right; -1 represents left
        self.fleet_direction = 1
        self.alien_points = 10

    def increase_alien_speed(self):
        if self.alien_speed < 4.5:
            self.alien_speed *= 1.5
        # if self.fleet_drop_speed < 20:
        #     self.fleet_drop_speed *= 1.5

        # test of branching and merging
        # TODO: add aliens to the game
        # branch deleted testing for update on github
        # testing if git is updating
        # TODO: add stars to background, using random() to place them
        # TODO: add alpha layer to images for transparency, and change background color to space black
