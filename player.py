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

        self.angle = 0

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

        if dx != 0 or dy != 0:
            self.angle = math.atan2(dy, dx)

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
        # Вычисляем позицию на экране
        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)

        # Функции для поворота точек вокруг центра
        # cos(angle) и sin(angle) дают нам направление
        cos_a = math.cos(self.angle)
        sin_a = math.sin(self.angle)

        # Вспомогательная функция для поворота точки (x, y) на угол
        def rotate_point(px, py):
            # Поворачиваем относительно центра (0, 0)
            return (
                screen_x + px * cos_a - py * sin_a,
                screen_y + px * sin_a + py * cos_a
            )

        # 1. Рюкзак
        back_pos = rotate_point(-6, 0)
        pygame.draw.circle(screen, (60, 60, 70), (int(back_pos[0]), int(back_pos[1])), 6)

        # 2. Руки
        left_hand = rotate_point(0, -8)  # Левая рука
        right_hand = rotate_point(0, 8)  # Правая рука
        pygame.draw.circle(screen, (220, 180, 150), (int(left_hand[0]), int(left_hand[1])), 3)
        pygame.draw.circle(screen, (220, 180, 150), (int(right_hand[0]), int(right_hand[1])), 3)

        # 3. Тело
        body_pos = rotate_point(0, 0)  # Тело в центре
        pygame.draw.circle(screen, (50, 100, 200), (int(body_pos[0]), int(body_pos[1])), 8)

        # 4. Голова
        head_pos = rotate_point(6, 0)
        pygame.draw.circle(screen, (255, 220, 180), (int(head_pos[0]), int(head_pos[1])), 5)

        # Глаза
        left_eye = rotate_point(8, -2)
        right_eye = rotate_point(8, 2)
        pygame.draw.circle(screen, (0, 0, 0), (int(left_eye[0]), int(left_eye[1])), 1)
        pygame.draw.circle(screen, (0, 0, 0), (int(right_eye[0]), int(right_eye[1])), 1)

        # 5. Волосы
        hair_pos = rotate_point(4, 0)
        pygame.draw.circle(screen, (80, 50, 30), (int(hair_pos[0]), int(hair_pos[1])), 5)
