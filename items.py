import pygame
from settings import GRAY, YELLOW


class Items:
    def __init__(self, game_map):
        self.items = []

        for position in game_map.item_positions:
            self.items.append({
                "type": position["type"],
                "x": position["x"],
                "y": position["y"],
                "alive": True
            })

    def collect(self, player):
        player_rect = pygame.Rect(
            int(player.x - player.radius),
            int(player.y - player.radius),
            player.radius * 2,
            player.radius * 2
        )

        for item in self.items:
            if not item["alive"]:
                continue

            item_rect = pygame.Rect(
                int(item["x"] - 10),
                int(item["y"] - 10),
                20,
                20
            )

            if player_rect.colliderect(item_rect):
                item["alive"] = False

                if item["type"] == "stone":
                    player.stones += 1

    def draw(self, screen, camera_x, camera_y):
        for item in self.items:
            if not item["alive"]:
                continue

            # Сдвигаем позицию предмета на смещение камеры
            screen_x = int(item["x"] - camera_x)
            screen_y = int(item["y"] - camera_y)

            if item["type"] == "stone":
                pygame.draw.circle(screen, GRAY, (screen_x, screen_y), 6)
