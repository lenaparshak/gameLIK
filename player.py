import pygame
import math

from settings import (
    PLAYER_SPEED,
    PLAYER_RADIUS,
    ECHO_RADIUS,
    ECHO_COOLDOWN,
    STONE_DAMAGE,
    STONE_NOISE,
    WHITE,
    GRAY,
    YELLOW
)


class Player:
    def __init__(self, game_map):
        self.x = game_map.player_start[0]
        self.y = game_map.player_start[1]
        self.speed = PLAYER_SPEED
        self.radius = PLAYER_RADIUS
        self.game_map = game_map

        self.stones = 2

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

        else:
            return

        effects.play("throw")

        target = None
        closest_dist = float('inf')

        for zombie in enemies:
            if not zombie.alive:
                continue

            dist = math.hypot(zombie.x - self.x, zombie.y - self.y)

            # Бросаем только если зомби ближе 300 пикселей
            if dist < 300 and dist < closest_dist:
                closest_dist = dist
                target = (zombie.x, zombie.y)

        # Если зомби нет, летим просто вперед (вправо)
        if target is None:
            target = (self.x + 100, self.y)

        effects.create_thrown_item(
            self.x,
            self.y,
            target,
            damage,
            noise,
            item_type,
            enemies,
            self.game_map
        )

    def update(self):
        if self.echo_cooldown > 0:
            self.echo_cooldown -= 1

    def draw(self, screen, camera_x, camera_y):
        # Игрок всегда в центре (или почти в центре) экрана
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)

        pygame.draw.circle(
            screen,
            WHITE,
            (screen_x, screen_y),
            self.radius
        )
