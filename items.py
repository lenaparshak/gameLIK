import pygame
from settings import GRAY, YELLOW

class Items:
def init(self, game_map): # ИСПРАВЛЕНО: добавлены два нижних подчеркивания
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
            elif item["type"] == "bottle":
                player.bottles += 1
            elif item["type"] == "herring":
                player.herrings += 1

def draw(self, screen):
    for item in self.items:
        if not item["alive"]:
            continue

        if item["type"] == "stone":
            pygame.draw.circle(
                screen,
                GRAY,
                (int(item["x"]), int(item["y"])),
                6
            )
        elif item["type"] == "bottle":
            pygame.draw.rect(
                screen,
                YELLOW,
                (int(item["x"] - 8), int(item["y"] - 10), 16, 20),
                2
            )
        elif item["type"] == "herring":
            pygame.draw.rect(
                screen,
                (180, 220, 255),
                (int(item["x"] - 10), int(item["y"] - 8), 20, 16),
                2
            )