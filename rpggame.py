import pygame
import sys
from settings import Settings
from player import Player


class RpgGame():
    def __init__(self):
        pygame.init()
        self.settings = Settings()
        # init settings and pygame
        self.original_width = self.settings.screen_width
        self.original_height = self.settings.screen_height
        self.screen = pygame.display.set_mode(
            (self.original_width, self.original_height))
        self.clock = pygame.time.Clock()
        self.draw = pygame.display.flip()
        self.running = True

    def _toggle_fullscreen(self):
        """ switch between full-screen and windowed mode """
        if not self.settings.is_fullscreen:
            # switch to full screen
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
            self.settings.is_fullscreen = True
            # Update the settings object to match the new surface size
            self.settings.screen_width = self.screen.get_rect().width
            self.settings.screen_height = self.screen.get_rect().height
        else:
            # switch to windowed mode using default size settings
            self.screen = pygame.display.set_mode(
                (self.original_width, self.original_height))
            # Switch back to windowed mode
            self.settings.is_fullscreen = False

    def _check_keydown_events(self, event):
        """ event key management """
        if event.key == pygame.K_RIGHT:
            self.player.moving_right = True
        elif event.key == pygame.K_d:
            self.player.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.player.moving_left = True
        elif event.key == pygame.K_a:
            self.player.moving_left = True
        elif event.key == pygame.K_UP:
            self.player.moving_up = True
        elif event.key == pygame.K_w:
            self.player.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.player.moving_down = True
        elif event.key == pygame.K_s:
            self.player.moving_down = True
        elif event.key == pygame.K_f:
            self._toggle_fullscreen()
        elif event.key == pygame.K_ESCAPE:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self.firing = True

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.player.moving_right = False
        elif event.key == pygame.K_d:
            self.player.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.player.moving_left = False
        elif event.key == pygame.K_a:
            self.player.moving_left = False
        elif event.key == pygame.K_UP:
            self.player.moving_up = False
        elif event.key == pygame.K_w:
            self.player.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.player.moving_down = False
        elif event.key == pygame.K_s:
            self.player.moving_down = False
        elif event.key == pygame.K_SPACE:
            self.firing = False

    def _check_events(self):
        """ watch for keyboard and mouse events. """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
             # respond to keypresses.
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
             # stop responding when key is let up
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def run_game(self):
        while self.running:
            self._check_events()
            self.draw
            self.clock.tick(60)


if __name__ == '__main__':
    game = RpgGame()
    game.run_game()
