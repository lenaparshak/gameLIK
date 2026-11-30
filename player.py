import math
import pygame

from settings import (
PLAYER_SPEED,
PLAYER_RADIUS,
ECHO_RADIUS,
ECHO_COOLDOWN,
STONE_DAMAGE,
BOTTLE_DAMAGE,
HERRING_DAMAGE,
STONE_NOISE,
BOTTLE_NOISE,
HERRING_NOISE,
WHITE,
GRAY,
YELLOW
)

class Player:
def init(self, game_map):
self.x = game_map.player_start[0]
self.y = game_map.player_start[1]
self.speed = PLAYER_SPEED
self.radius = PLAYER_RADIUS
    self.stones = 2
    self.bottles = 0
    self.herrings = 0

    self.echo_cooldown = 0
    self.alive = True

def move(self, keys, game_map):
    dx = 0
    dy = 0

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        dx -= self.speed

    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        dx += self.speed

    if keys[pygame.K_UP] or keys[pygame.K_w]:
        dy -= self.speed

    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        dy += self.speed

    rect = pygame.Rect(
        int(self.x + dx - self.radius),
        int(self.y + dy - self.radius),
        self.radius * 2,
        self.radius * 2
    )

    if game_map.can_move(rect):
        self.x += dx
        self.y += dy

def make_echo(self, enemies, effects):
    if self.echo_cooldown > 0:
        return

    effects.create_echo(self.x, self.y)
    effects.play("echo")

    self.echo_cooldown = ECHO_COOLDOWN

    for enemy in enemies:
        enemy.hear_echo(self.x, self.y, ECHO_RADIUS)

def throw_item(self, item_type, enemies, effects):
    if item_type == "stone" and self.stones > 0:
        self.stones -= 1
        damage = STONE_DAMAGE
        noise = STONE_NOISE

    elif item_type == "bottle" and self.bottles > 0:
        self.bottles -= 1
        damage = BOTTLE_DAMAGE
        noise = BOTTLE_NOISE

    elif item_type == "herring" and self.herrings > 0:
        self.herrings -= 1
        damage = HERRING_DAMAGE
        noise = HERRING_NOISE

    else:
        return

    effects.play("throw")

    target = (
        self.x + 100,
        self.y
    )

    effects.create_thrown_item(
        self.x,
        self.y,
        target,
        damage,
        noise,
        item_type,
        enemies
    )

def update(self):
    if self.echo_cooldown > 0:
        self.echo_cooldown -= 1

def draw(self, screen):
    pygame.draw.circle(
        screen,
        WHITE,
        (int(self.x), int(self.y)),
        self.radius
    )