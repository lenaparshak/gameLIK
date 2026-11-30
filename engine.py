import pygame

from settings import WIDTH, HEIGHT, FPS, TITLE
from map import Map
from player import Player
from enemies import Enemies
from items import Items
from effects import Effects
from ui import draw_hud, draw_menu, draw_end

class Engine:
def init(self): # ИСПРАВЛЕНО: двойное подчеркивание
pygame.init()

    self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)

    self.clock = pygame.time.Clock()
    self.font = pygame.font.SysFont(None, 28)
    self.big_font = pygame.font.SysFont(None, 56)

    self.state = "menu"
    self.win = False
    self.running = True

    self.load_game()

def load_game(self):
    self.game_map = Map()
    self.player = Player(self.game_map)
    self.enemies = Enemies(self.game_map)
    self.items = Items(self.game_map)
    self.effects = Effects()

def handle_events(self):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            self.running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.running = False

            if self.state == "menu" and event.key == pygame.K_RETURN:
                self.state = "playing"

            if self.state == "playing":
                if event.key == pygame.K_e:
                    self.player.make_echo(
                        self.enemies.zombies,
                        self.effects
                    )

                if event.key == pygame.K_1:
                    self.player.throw_item(
                        "stone",
                        self.enemies.zombies,
                        self.effects
                    )

                if event.key == pygame.K_2:
                    self.player.throw_item(
                        "bottle",
                        self.enemies.zombies,
                        self.effects
                    )

                if event.key == pygame.K_3:
                    self.player.throw_item(
                        "herring",
                        self.enemies.zombies,
                        self.effects
                    )

            if self.state == "end" and event.key == pygame.K_r:
                self.load_game()
                self.state = "playing"

def update(self):
    keys = pygame.key.get_pressed()

    if self.state != "playing":
        return

    self.player.move(keys, self.game_map)
    self.player.update()
    self.items.collect(self.player)
    self.effects.update_thrown_items(self.enemies)

    caught = self.enemies.update(self.player)

    if caught:
        self.win = False
        self.state = "end"
        self.effects.play("lose")

    player_rect = pygame.Rect(
        int(self.player.x - self.player.radius),
        int(self.player.y - self.player.radius),
        self.player.radius * 2,
        self.player.radius * 2
    )

    if player_rect.colliderect(self.game_map.exit_rect):
        self.win = True
        self.state = "end"
        self.effects.play("win")

    self.effects.update()

def draw(self):
    if self.state == "menu":
        draw_menu(self.screen, self.big_font, self.font)

    elif self.state == "playing":
        self.game_map.draw(self.screen)
        self.items.draw(self.screen)
        self.effects.draw(self.screen)
        self.enemies.draw(self.screen)
        self.player.draw(self.screen)
        draw_hud(self.screen, self.player, self.font)

    elif self.state == "end":
        self.game_map.draw(self.screen)
        self.items.draw(self.screen)
        self.effects.draw(self.screen)
        self.enemies.draw(self.screen)
        self.player.draw(self.screen)
        draw_hud(self.screen, self.player, self.font)
        draw_end(
            self.screen,
            self.big_font,
            self.font,
            self.win
        )

def run(self):
    while self.running:
        self.handle_events()
        self.update()
        self.draw()

        pygame.display.flip()
        self.clock.tick(FPS)

    pygame.quit()