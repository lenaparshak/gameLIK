import pygame
import math

from settings import WIDTH, HEIGHT, FPS, TITLE, TILE
from map import Map
from player import Player
from enemies import Enemies
from items import Items
from effects import Effects
from ui import draw_hud, draw_menu, draw_end

import level1
import level2
import level3


class Engine:
    def __init__(self):
        pygame.init()

        # Получаем реальное разрешение монитора
        info = pygame.display.Info()
        self.screen_width = info.current_w
        self.screen_height = info.current_h

        # Создаем полноэкранное окно
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height),
            pygame.FULLSCREEN
        )

        pygame.display.set_caption(TITLE)

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 28)
        self.big_font = pygame.font.SysFont(None, 56)

        self.state = "menu"
        self.win = False
        self.running = True

        self.camera_x = 0
        self.camera_y = 0

        # Список всех уровней
        self.levels = [level1.LEVEL, level2.LEVEL, level3.LEVEL]
        self.current_level_index = 0

        self.load_game()

    def load_game(self):
        # Берем текущий уровень из списка
        current_level_data = self.levels[self.current_level_index]

        self.game_map = Map(current_level_data)
        self.player = Player(self.game_map)
        self.enemies = Enemies(self.game_map)
        self.items = Items(self.game_map)
        self.effects = Effects()

        # Сброс камеры
        self.camera_x = 0
        self.camera_y = 0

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
                        self.player.make_echo(self.enemies.zombies, self.effects)
                    if event.key == pygame.K_1:
                        self.player.throw_item("stone", self.enemies.zombies, self.effects)

                if self.state == "end" and event.key == pygame.K_r:
                    # При рестарте начинаем с первого уровня
                    self.current_level_index = 0
                    self.load_game()
                    self.state = "playing"

    def update(self):
        keys = pygame.key.get_pressed()

        if self.state != "playing":
            return

        # Движение камеры
        target_camera_x = self.player.x - self.screen_width // 2
        target_camera_y = self.player.y - self.screen_height // 2

        self.camera_x += (target_camera_x - self.camera_x) * 0.1
        self.camera_y += (target_camera_y - self.camera_y) * 0.1

        # Ограничение камеры краями карты
        map_width_pixels = len(self.levels[self.current_level_index][0]) * TILE
        map_height_pixels = len(self.levels[self.current_level_index]) * TILE

        if map_width_pixels < self.screen_width:
            self.camera_x = (map_width_pixels - self.screen_width) / 2
        else:
            self.camera_x = max(0, min(self.camera_x, map_width_pixels - self.screen_width))

        if map_height_pixels < self.screen_height:
            self.camera_y = (map_height_pixels - self.screen_height) / 2
        else:
            self.camera_y = max(0, min(self.camera_y, map_height_pixels - self.screen_height))

        # Обновление игровых объектов
        self.player.move(keys, self.game_map)
        self.player.update()
        self.items.collect(self.player)
        self.effects.update_thrown_items(self.enemies)

        caught = self.enemies.update(self.player, self.game_map)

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

        # Проверка на выход
        if player_rect.colliderect(self.game_map.exit_rect):
            # Если это был последний уровень — победа
            if self.current_level_index == len(self.levels) - 1:
                self.win = True
                self.state = "end"
                self.effects.play("win")
            else:
                # Иначе переход на следующий уровень
                self.current_level_index += 1
                self.load_game()
                # Маленькая задержка перед загрузкой следующего уровня не нужна,
                # мы просто мгновенно перезагружаем карту

        self.effects.update()

    def draw(self):
        if self.state == "menu":
            draw_menu(self.screen, self.big_font, self.font)

        elif self.state in ("playing", "end"):
            self.game_map.draw(self.screen, self.camera_x, self.camera_y)
            self.items.draw(self.screen, self.camera_x, self.camera_y)
            self.enemies.draw(self.screen, self.camera_x, self.camera_y)
            self.effects.draw(self.screen, self.camera_x, self.camera_y)

            darkness = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
            darkness.fill((0, 0, 0, 255))

            player_screen_x = int(self.player.x - self.camera_x)
            player_screen_y = int(self.player.y - self.camera_y)

            max_radius = 60
            steps = 20

            # Рисуем от большого к маленькому
            for i in range(steps):
                progress = i / steps

                # Радиус уменьшается
                r = int(max_radius * (1 - progress))

                # Прозрачность увеличивается к центру
                alpha = int(255 * (1 - progress))

                if r > 0:
                    pygame.draw.circle(
                        darkness,
                        (0, 0, 0, alpha),
                        (player_screen_x, player_screen_y),
                        r
                    )


            for echo in self.effects.echoes:
                echo_screen_x = int(echo["x"] - self.camera_x)
                echo_screen_y = int(echo["y"] - self.camera_y)
                echo_radius = int(echo["radius"])

                if echo_radius > 0:
                    # Рисуем плавный градиент для каждого эха
                    # Количество слоев можно менять (10-20)
                    echo_steps = 15

                    for i in range(echo_steps):
                        progress = i / echo_steps

                        # Радиус уменьшается
                        r = int(echo_radius * (1 - progress))

                        # Прозрачность растет к центру (в центре полностью прозрачно)
                        alpha = int(255 * (1 - progress))

                        if r > 0:
                            pygame.draw.circle(
                                darkness,
                                (0, 0, 0, alpha),
                                (echo_screen_x, echo_screen_y),
                                r
                            )

            self.screen.blit(darkness, (0, 0))

            self.player.draw(self.screen, self.camera_x, self.camera_y)
            draw_hud(self.screen, self.player, self.font)

            if self.state == "playing":
                level_text = self.font.render(f"Уровень {self.current_level_index + 1} / {len(self.levels)}", True,
                                              (200, 200, 200))
                self.screen.blit(level_text, (self.screen_width - 200, 15))

            if self.state == "end":
                draw_end(self.screen, self.big_font, self.font, self.win)

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()

            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
