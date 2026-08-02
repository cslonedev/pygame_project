# import system events
import sys

# import pygame modules and classes.
import pygame

# import settings from settings file
from settings import Settings

# import ship image file
from ship import Ship

# import bullets
from bullet import Bullet

# import alien
from alien import Alien

# import time
from time import sleep

# import game stats
from game_stats import GameStats

# import button
from button import Button

# import scoreboard
from scoreboard import Scoreboard


# lower number bigger hit box, bigger number smaller hitbox
def collide_shrunk(sprite1, sprite2, shrink=0.5):
    """Collision check using rects shrunk by 'shrink' fraction on each axis."""
    rect1 = sprite1.rect.inflate(-sprite1.rect.width *
                                 shrink, -sprite1.rect.height * shrink)
    rect2 = sprite2.rect.inflate(-sprite2.rect.width *
                                 shrink, -sprite2.rect.height * shrink)
    return rect1.colliderect(rect2)


class AlienInvasion:
    def __init__(self):
        """ initialize pygame, settings, and screen object. """
        pygame.init()
        # init music mixer
        pygame.mixer.init()
        pygame.mixer.music.load("music/8bitmusic.mp3")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)
        # init sound effects
        self.ship_fire = pygame.mixer.Sound("sounds/shipfire.mp3")
        self.ship_fire.set_volume(0.6)
        self.alien_hit = pygame.mixer.Sound("sounds/alienhit.mp3")
        self.alien_hit.set_volume(0.6)
        # game is running
        self.running = True
        self.game_active = False
        # last shot time
        self.last_shot_time = 0
        # set up the clock for controlling the frame rate
        self.clock = pygame.time.Clock()
        # initialize settings.
        self.settings = Settings()
        # screen size defaults for back from full screen so window maintains original sizing
        self.original_width = self.settings.screen_width
        self.original_height = self.settings.screen_height
        # set display settings for pygame window
        self.screen = pygame.display.set_mode(
            (self.original_width, self.original_height))
        # set the title of the game window.
        pygame.display.set_caption("Safe Space Invaders")
        # load and scale the background image to screen
        self.bg_image = pygame.image.load("images/space.jpg").convert()
        self.bg_image = pygame.transform.scale(
            self.bg_image, (self.settings.screen_width, self.settings.screen_height))
        # create an instance to store game stats, and create a scoreboard
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)
        # create an instance of ship, and pass the class AlienInvasion into it as a param
        self.ship = Ship(self)
        # create an instance of bullet, and create a group
        self.bullets = pygame.sprite.Group()
        # track space event false when key not pressed/default
        self.firing = False
        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        self.play_button = Button(self, "Play")

    def _start_game(self):
        """ Reset game state and start new game """
        self.settings = Settings()
        self.stats.reset_stats()
        self.sb.prep_score()
        self.sb.prep_level()
        self.sb.prep_lives()
        self.game_active = True
        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship.center_ship()

    def _ship_hit(self):
        if self.stats.ships_left > 0:
            self.stats.ships_left -= 1
            self.sb.prep_lives()
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False

    def _fire_bullet(self):
        """ time in milliseconds since init """
        current_time = pygame.time.get_ticks()
        # limit the number of bullets on screen at one time
        if self.running and len(self.bullets) < self.settings.bullets_allowed:
            if current_time - self.last_shot_time >= self.settings.shot_delay:
                # create a new bullet and add it to the bullets group.
                new_bullet = Bullet(self)
                self.bullets.add(new_bullet)
                self.last_shot_time = current_time
                self.ship_fire.play()

    def _update_bullets(self):
        """ update bullets x, y POS after checking for events, but before redrawing screen """
        self.bullets.update()
        # remove bullets that have disappeared off the top of the screen.
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True)
        if collisions:
            self.alien_hit.play()
            self.stats.score += self.settings.alien_points
            self.sb.prep_score()
            self.sb.check_high_score()
        if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_alien_speed()

            # increase level.
            self.stats.level += 1
            self.sb.prep_level()

    def _check_aliens_bottom(self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    def _update_aliens(self):
        """ Update the positions of all aliens int he fleet. """
        self._check_fleet_edges()
        self.aliens.update()
        # check for alien-ship collisions.
        if pygame.sprite.spritecollideany(self.ship, self.aliens, collided=collide_shrunk):
            self._ship_hit()
        self._check_aliens_bottom()

    def _create_fleet(self):
        """Create the fleet of aliens."""
        # Create an alien and keep adding aliens until there's no room left.
        # Spacing between aliens is one alien width and one alien height.
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = alien_width, alien_height
        # make these ints smaller for more aliens, and larger for less
        while current_y < (self.settings.screen_height - 12 * alien_height):
            while current_x < (self.settings.screen_width - 5 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width
            # Finished a row; reset x value, and increment y value.
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        """Create an alien and place it in the fleet."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        """ check for aliens that have reached an edge """
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """ Drop the entire fleet and change the fleet's direction """
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def run_game(self):
        """ start the main loop for the game."""
        while self.running:
            # check for events (keypresses, mouse clicks)
            self._check_events()
            if self.game_active:
                # update ship x, y POS after checking for events, but before redrawing screen
                self.ship.update()
                # update alien x, y POS
                self._update_aliens()
                # if firing is True keep firing bullets firing only true when space held down
                if self.firing:
                    self._fire_bullet()
                # redraw bullets to the screen
                self._update_bullets()
                # redraw the screen during each pass through the loop
            self._update_screen()
            # limit to 60 frames per second
            self.clock.tick(60)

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
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        if self.play_button.rect.collidepoint(mouse_pos):
            if not self.game_active:
                self._start_game()
                self.sb.prep_score()
                self.sb.prep_level()
                pygame.mouse.set_visible(False)

    # def _toggle_fullscreen(self):
    #     """ switch between full-screen and windowed mode """
    #     if not self.settings.is_fullscreen:
    #         # switch to full screen
    #         self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    #         self.settings.is_fullscreen = True
    #         # Update the settings object to match the new surface size
    #         self.settings.screen_width = self.screen.get_rect().width
    #         self.settings.screen_height = self.screen.get_rect().height
    #     else:
    #         # switch to windowed mode using default size settings
    #         self.screen = pygame.display.set_mode(
    #             (self.original_width, self.original_height))
    #         # Switch back to windowed mode
    #         self.settings.is_fullscreen = False
    #     # Update the ship's screen reference and center it
    #     self.ship.screen = self.screen
    #     self.ship.screen_rect = self.screen.get_rect()
    #     # Recalculate positions
    #     self.ship.rect.midbottom = self.ship.screen_rect.midbottom
    #     self.ship.x = float(self.ship.rect.x)
    #     self.ship.y = float(self.ship.rect.y)

    def _check_keydown_events(self, event):
        """ event key management """
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_d:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_a:
            self.ship.moving_left = True
        # elif event.key == pygame.K_UP:
        #     self.ship.moving_up = True
        # elif event.key == pygame.K_w:
        #     self.ship.moving_up = True
        # elif event.key == pygame.K_DOWN:
        #     self.ship.moving_down = True
        # elif event.key == pygame.K_s:
        #     self.ship.moving_down = True
        # elif event.key == pygame.K_f:
        #     self._toggle_fullscreen()
        elif event.key == pygame.K_ESCAPE:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self.firing = True

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_d:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif event.key == pygame.K_a:
            self.ship.moving_left = False
        # elif event.key == pygame.K_UP:
        #     self.ship.moving_up = False
        # elif event.key == pygame.K_w:
        #     self.ship.moving_up = False
        # elif event.key == pygame.K_DOWN:
        #     self.ship.moving_down = False
        # elif event.key == pygame.K_s:
        #     self.ship.moving_down = False
        elif event.key == pygame.K_SPACE:
            self.firing = False
        elif event.key == pygame.K_RETURN:
            if not self.game_active:
                self._start_game()
                pygame.mouse.set_visible(False)

    def _update_screen(self):
        """ redraw the screen during each pass through the loop. """
        self.screen.blit(self.bg_image, (0, 0))
        # draw bullet, from the list of bullets
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        # redraw the ship at every pass through the loop.
        self.ship.blitship()
        # redraw the aliens at every pass through the loop
        self.aliens.draw(self.screen)
        # draw the score information.
        self.sb.show_score()
        # Draw the play button if the game is inactive.
        if not self.game_active:
            self.play_button.draw_button()
        # make the most recently drawn screen visible (who named this flip???)
        pygame.display.flip()


def main():
    ai = AlienInvasion()
    ai.run_game()


if __name__ == '__main__':
    main()
