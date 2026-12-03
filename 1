import math
import pygame

from settings import (
    ZOMBIE_HP,
    ZOMBIE_SPEED,
    ZOMBIE_ATTACK_DISTANCE,
    RED
)


class Zombie:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.hp = ZOMBIE_HP
        self.target = None
        self.speed = ZOMBIE_SPEED

    def hear_echo(self, x, y, loudness):
        if self.hp <= 0:
            return

        distance = math.hypot(self.x - x, self.y - y)

        if distance <= loudness:
            self.target = [x, y]

    def hear_noise(self, x, y, loudness):
        if self.hp <= 0:
            return

        distance = math.hypot(self.x - x, self.y - y)

        if distance <= loudness:
            self.target = [x, y]

    def take_damage(self, damage):
        if self.hp > 0:
            self.hp -= damage

    def update(self, player):
        if self.hp <= 0:
            return False

        if self.target:
            dx = self.target[0] - self.x
            dy = self.target[1] - self.y
            distance = math.hypot(dx, dy)

            if distance > 5:
                self.x += dx / distance * self.speed
                self.y += dy / distance * self.speed
            else:
                self.target = None

        player_distance = math.hypot(
            self.x - player.x,
            self.y - player.y
        )

        if player_distance < ZOMBIE_ATTACK_DISTANCE:
            player.alive = False
            return True

        return False

    def draw(self, screen):
        if self.hp > 0:
            pygame.draw.circle(
                screen,
                RED,
                (int(self.x), int(self.y)),
                11
            )


class Enemies:
    def __init__(self, game_map):
        self.zombies = []

        for position in game_map.zombie_positions:
            self.zombies.append(Zombie(position[0], position[1]))

    def update(self, player):
        for zombie in self.zombies:
            if zombie.update(player):
                return True

        return False

    def draw(self, screen):
        for zombie in self.zombies:
            zombie.draw(screen)
