import pygame
from settings import TILE, DARK_BLUE, GREEN

class Map:
    def __init__(self, level_data):
        self.level_data = level_data
        self.walls = []
        self.player_start = (0, 0)
        self.exit_rect = pygame.Rect(0, 0, TILE, TILE)
        self.item_positions = []
        self.zombie_positions = []

        self.load_level()

    def load_level(self):
        for row, line in enumerate(self.level_data):
            for col, char in enumerate(line):
                x = col * TILE
                y = row * TILE

                if char == "#":
                    self.walls.append(pygame.Rect(x, y, TILE, TILE))

                elif char == "A":
                    self.player_start = (x + TILE // 2, y + TILE // 2)

                elif char == "B":
                    self.exit_rect = pygame.Rect(x, y, TILE, TILE)

                elif char in "C":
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

    def draw(self, screen, camera_x, camera_y):
        screen.fill((0, 0, 0))

        for wall in self.walls:
            wall_rect = pygame.Rect(
                wall.x - camera_x,
                wall.y - camera_y,
                wall.width,
                wall.height
            )
            pygame.draw.rect(screen, DARK_BLUE, wall_rect)

        exit_rect_draw = pygame.Rect(
            self.exit_rect.x - camera_x,
            self.exit_rect.y - camera_y,
            self.exit_rect.width,
            self.exit_rect.height
        )
        pygame.draw.rect(screen, GREEN, exit_rect_draw, 4)

    def can_move(self, rect):
        return not any(rect.colliderect(wall) for wall in self.walls)

    def is_walkable(self, col, row):
        if row < 0 or row >= len(self.level_data) or col < 0 or col >= len(self.level_data[0]):
            return False
        return self.level_data[row][col] != "#"

    def get_ray_collision(self, start_x, start_y, end_x, end_y):

        for wall in self.walls:
            if self.line_intersects_rect(start_x, start_y, end_x, end_y, wall):
                return True
        return False

    def line_intersects_rect(self, x1, y1, x2, y2, rect):

        if rect.collidepoint(x1, y1) or rect.collidepoint(x2, y2):
            return True

        if self.lines_intersect(x1, y1, x2, y2, rect.left, rect.top, rect.right, rect.top):
            return True

        if self.lines_intersect(x1, y1, x2, y2, rect.left, rect.bottom, rect.right, rect.bottom):
            return True

        if self.lines_intersect(x1, y1, x2, y2, rect.left, rect.top, rect.left, rect.bottom):
            return True

        if self.lines_intersect(x1, y1, x2, y2, rect.right, rect.top, rect.right, rect.bottom):
            return True

        return False

    def lines_intersect(self, ax, ay, bx, by, cx, cy, dx, dy):

        def ccw(px, py, qx, qy, rx, ry):
            return (qx - px) * (ry - py) - (qy - py) * (rx - px)

        d1 = ccw(ax, ay, bx, by, cx, cy)
        d2 = ccw(ax, ay, bx, by, dx, dy)
        d3 = ccw(cx, cy, dx, dy, ax, ay)
        d4 = ccw(cx, cy, dx, dy, bx, by)

        if ((d1 > 0 and d2 < 0) or (d1 < 0 and d2 > 0)) and \
                ((d3 > 0 and d4 < 0) or (d3 < 0 and d4 > 0)):
            return True
        return False
