import math
import random
import pygame

from settings import CYAN, GRAY, YELLOW


class Effects:
    def __init__(self):
        self.echoes = []
        self.thrown_items = []
        self.shake = 0
        self.sounds = {}

        self._shake_offset = (0, 0)
        self._shake_offset_frame = -1

        self.load_sounds()

    def load_sounds(self):
        sound_files = {
            "echo": "sounds/echo.wav",
            "throw": "sounds/throw.wav",
            "hit": "sounds/hit.wav",
            "zombie": "sounds/zombie.wav",
            "win": "sounds/win.wav",
            "lose": "sounds/lose.wav"
        }

        for name, path in sound_files.items():
            try:
                self.sounds[name] = pygame.mixer.Sound(path)
            except Exception:
                self.sounds[name] = None

    def play(self, name):
        sound = self.sounds.get(name)
        if sound:
            sound.play()

    def create_echo(self, x, y):
        if len(self.echoes) > 30:
            return

        self.echoes.append({
            "x": x,
            "y": y,
            "radius": 10,
            "speed": 4,
            "life": 120
        })
        self.add_shake(4)

    def create_thrown_item(
        self,
        x,
        y,
        target,
        damage,
        noise,
        item_type,
        enemies,
        game_map
    ):
        self.thrown_items.append({
            "x": x,
            "y": y,
            "target": target,
            "damage": damage,
            "noise": noise,
            "type": item_type,
            "map": game_map
        })

    def update_thrown_items(self, enemies):
        for item in self.thrown_items[:]:
            target_x, target_y = item["target"]
            dx = target_x - item["x"]
            dy = target_y - item["y"]
            distance = math.hypot(dx, dy)

            if distance < 8:
                for zombie in enemies.zombies:
                    if not zombie.alive:
                        continue

                    zombie_distance = math.hypot(
                        zombie.x - item["x"],
                        zombie.y - item["y"]
                    )
                    if zombie_distance < 25:
                        zombie.take_damage(item["damage"])

                self.play("hit")

                for zombie in enemies.zombies:
                    if not zombie.alive:
                        continue
                    zombie.hear_noise(
                        item["x"],
                        item["y"],
                        item["noise"]
                    )

                self.thrown_items.remove(item)
                continue

            step = min(10, distance)
            next_x = item["x"] + dx / distance * step
            next_y = item["y"] + dy / distance * step

            projectile_rect = pygame.Rect(
                int(next_x - 4),
                int(next_y - 4),
                8,
                8
            )

            if not item["map"].can_move(projectile_rect):
                self.play("hit")
                for zombie in enemies.zombies:
                    if not zombie.alive:
                        continue
                    zombie.hear_noise(
                        item["x"],
                        item["y"],
                        item["noise"]
                    )

                self.thrown_items.remove(item)
                continue

            item["x"] = next_x
            item["y"] = next_y

    def add_shake(self, strength):
        self.shake = max(self.shake, strength)

    def update(self):
        # Тряска
        if self.shake > 0:
            self.shake -= 1

        # Эхо
        for echo in self.echoes[:]:
            echo["radius"] += echo["speed"]
            echo["life"] -= 1

            if echo["life"] <= 0:
                self.echoes.remove(echo)

    def get_offset(self, frame=None):
        if self.shake <= 0:
            return (0, 0)

        if frame is not None:
            if frame == self._shake_offset_frame:
                return self._shake_offset
            self._shake_offset_frame = frame

        self._shake_offset = (
            random.randint(-self.shake, self.shake),
            random.randint(-self.shake, self.shake)
        )
        return self._shake_offset

    def draw(self, screen, camera_x, camera_y):
        # Эхо — расширяющиеся кольца
        for echo in self.echoes:
            alpha = max(0, int(255 * (echo["life"] / 120)))
            radius = int(echo["radius"])

            screen_x = int(echo["x"] - camera_x)
            screen_y = int(echo["y"] - camera_y)

            if radius <= 0:
                continue

            echo_surface = pygame.Surface(
                (radius * 2 + 2, radius * 2 + 2),
                pygame.SRCALPHA
            )
            pygame.draw.circle(
                echo_surface,
                (*CYAN, alpha),
                (radius + 1, radius + 1),
                radius,
                2
            )
            screen.blit(
                echo_surface,
                (screen_x - radius - 1, screen_y - radius - 1)
            )

        # Брошенные предметы
        for item in self.thrown_items:
            color = GRAY if item["type"] == "stone" else YELLOW
            screen_x = int(item["x"] - camera_x)
            screen_y = int(item["y"] - camera_y)
            pygame.draw.circle(screen, color, (screen_x, screen_y), 5)
