import pygame

from settings import TILE, DARK_BLUE, GREEN

LEVEL = [
"####################",
"#A...#......#....C.#",
"#.##.#.####.#.##.#.#",
"#.#..#....#.#..#.#.#",
"#.#.####.#.#.##.#.#.",
"#...#..#.#...#..#..#",
"###..#.#.####.##.#.#",
"#C...#.#....#.#..#.#",
"#.####.####.#.#.##.#",
"#.#....#..#...#.#..#",
"#.#.####..#.###.#.##",
"#...#....#...#...#.#",
"#####.####.#.#.###.#",
"#.....#....#.#...#.#",
"#.###.#.####.###.#.#",
"#.#...#.#......#...#",
"#.#.###.#.####.###.#",
"#.#.....#....#...#.#",
"#...#####....#..ZB.#",
"####################"
]

class Map:
    def init(self):
        self.walls = []
        self.player_start = (0, 0)
        self.exit_rect = pygame.Rect(0, 0, TILE, TILE)
        self.item_positions = []
        self.zombie_positions = []

        self.load_level()

def load_level(self):
    for row, line in enumerate(LEVEL):
        for col, char in enumerate(line):
            x = col * TILE
            y = row * TILE

            if char == "#":
                self.walls.append(pygame.Rect(x, y, TILE, TILE))

            elif char == "A":
                self.player_start = (x + TILE // 2, y + TILE // 2)

            elif char == "B":
                self.exit_rect = pygame.Rect(x, y, TILE, TILE)

            elif char in ("C", "Bt", "H"):
                self.item_positions.append({
                    "type": self.get_item_type(char),
                    "x": x + TILE // 2,
                    "y": y + TILE // 2
                })

            elif char == "Z":
                self.zombie_positions.append(
                    (x + TILE // 2, y + TILE // 2)
                )

def get_item_type(self, char):
    if char == "C":
        return "stone"
    if char == "Bt":
        return "bottle"
    if char == "H":
        return "herring"

def draw(self, screen):
    screen.fill((8, 8, 10))

    for wall in self.walls:
        pygame.draw.rect(screen, DARK_BLUE, wall)

    pygame.draw.rect(screen, GREEN, self.exit_rect, 4)

def can_move(self, rect):
    return not any(rect.colliderect(wall) for wall in self.walls)