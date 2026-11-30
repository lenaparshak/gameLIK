import math
import random
import pygame

from settings import CYAN, GRAY, YELLOW

class Effects:
    def init(self):
        self.echoes = []
        self.thrown_items = []
        self.shake = 0
        self.sounds = {}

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
    self.echoes.append({
        "x": x,
        "y": y,
        "radius": 10,
        "speed": 6,
        "life": 30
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
    enemies
):
    self.thrown_items.append({
        "x": x,
        "y": y,
        "target": target,
        "damage": damage,
        "noise": noise,
        "type": item_type
    })

def update_thrown_items(self, enemies):
    for item in self.thrown_items[:]:
        target_x, target_y = item["target"]
        dx = target_x - item["x"]
        dy = target_y - item["y"]
        distance = math.hypot(dx, dy)

        if distance < 8:
            for zombie in enemies.zombies:
                zombie_distance = math.hypot(
                    zombie.x - item["x"],
                    zombie.y - item["y"]
                )

                if zombie_distance < 25:
                    zombie.take_damage(item["damage"])
                    self.play("hit")

            for zombie in enemies.zombies:
                zombie.hear_noise(
                    item["x"],
                    item["y"],
                    item["noise"]
                )

            self.thrown_items.remove(item)
            continue

        item["x"] += dx / distance * 10
        item["y"] += dy / distance * 10

def add_shake(self, strength):
    self.shake = strength

def update(self):
    if self.shake > 0:
        self.shake -= 1

def get_offset(self):
    if self.shake <= 0:
        return (0, 0)

    return (
        random.randint(-self.shake, self.shake),
        random.randint(-self.shake, self.shake)
    )

def draw(self, screen):
    for echo in self.echoes[:]:
        echo["radius"] += echo["speed"]
        echo["life"] -= 1

        if echo["life"] <= 0:
            self.echoes.remove(echo)
            continue

        pygame.draw.circle(
            screen,
            CYAN,
            (int(echo["x"]), int(echo["y"])),
            int(echo["radius"]),
            3
        )

    for item in self.thrown_items:
        color = GRAY if item["type"] == "stone" else YELLOW

        pygame.draw.circle(
            screen,
            color,
            (int(item["x"]), int(item["y"])),
            5
        )