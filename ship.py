import pygame


class Ship:
    def __init__(self, AlienInvasion):
        """ initialize the ship and set its starting position. """
        self.screen = AlienInvasion.screen
        # get the screen's rect attribute.
        self.screen_rect = AlienInvasion.screen.get_rect()
        # ship settings
        self.settings = AlienInvasion.settings
        # load the ship image
        self.image = pygame.image.load("images/trumphead.bmp").convert_alpha()
        # replace "ship" with any other file name from the same path
        # make sure to include correct file extension and use double backslashes for Windows path
        """ use .convert_alpha() for other file types """
        # get the rect attribute for the image.
        self.rect = self.image.get_rect()
        # start each new ship at the bottom center of the screen.
        self.rect.midbottom = self.screen_rect.midbottom
        # store a float for the ship's exact horizontal position
        self.x = float(self.rect.x)
        # store a float for the ship's exact vertical positon
        self.y = float(self.rect.y)
        # Movement flag; start with a ship that's not moving  
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def update(self):
        """ update the ship's position based on movement flags. """
        # ensure the ships stays within the screen right side
        if self.moving_right and self.rect.right < self.screen_rect.right:
            # update ship x, y POS when True based on the ship's x value, not the rect??
            # (thats the same thing what are you talking about crash course lol)
            self.x += self.settings.ship_speed
        # ensure ship stays within the screen left side
        if self.moving_left and self.rect.left > self.screen_rect.left:
            self.x -= self.settings.ship_speed
        # ensure the ship stays within the screen top side.
        if self.moving_up and self.rect.top > self.screen_rect.top:
            self.y -= self.settings.ship_speed
        # ensure the ship stays within the screen bottom side
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.ship_speed
        # Update rect object from self.x
        self.rect.x = self.x
        # Update rect object from self.y
        self.rect.y = self.y

    def blitship(self):
        """ draw the ship at its current location. apply surface to surface destination (is this drawing the ship to the rect???) """
        self.screen.blit(self.image, self.rect)
