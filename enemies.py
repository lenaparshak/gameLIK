import math
import pygame
import heapq
from settings import PLAYER_RADIUS, TILE


class Zombie:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 2.0
        self.radius = 12
        self.alive = True

        # Таймер памяти: сколько кадров зомби помнит, куда бежать
        self.sound_timer = 0

        # Текущий путь (список точек)
        self.path = []
        self.last_target_pos = None

    def hear_echo(self, x, y, radius):
        # Мы убрали проверку расстояния. Зомби реагирует на эхо всегда.
        self.sound_timer = 180  # 3 секунды памяти
        self.last_target_pos = (x, y)
        self.path = []  # Сбрасываем старый путь, чтобы проложить новый к точке эха

    def hear_noise(self, x, y, noise_radius):
        dist = math.hypot(self.x - x, self.y - y)
        if dist < noise_radius:
            self.sound_timer = 120
            self.last_target_pos = (x, y)
            self.path = []

    def take_damage(self, damage):
        if damage > 0:
            self.alive = False

    def update(self, player, game_map):
        if not self.alive:
            return False

        # 1. Обновляем таймер памяти
        if self.sound_timer > 0:
            self.sound_timer -= 1
        else:
            self.last_target_pos = None
            self.path = []

        # 2. Если помним цель, строим путь
        if self.last_target_pos:
            # Если пути нет, строим новый
            if not self.path:
                # Вычисляем, в какой клетке сетки находится зомби
                start_col = int(self.x // TILE)
                start_row = int(self.y // TILE)

                # Вычисляем, в какой клетке сетки находится точка эха
                target_col = int(self.last_target_pos[0] // TILE)
                target_row = int(self.last_target_pos[1] // TILE)

                # Строим путь с помощью A*
                self.path = self.find_path(
                    start_col, start_row,
                    target_col, target_row,
                    game_map
                )

            # 3. Идем по пути
            if self.path:
                next_x, next_y = self.path[0]

                # Если достигли текущей точки пути, удаляем её и берем следующую
                if math.hypot(self.x - next_x, self.y - next_y) < 5:
                    self.path.pop(0)
                else:
                    # Двигаемся к точке
                    dx = next_x - self.x
                    dy = next_y - self.y
                    dist = math.hypot(dx, dy)

                    if dist > 0:
                        self.x += (dx / dist) * self.speed
                        self.y += (dy / dist) * self.speed

        # 4. Проверка, поймал ли зомби игрока
        if math.hypot(self.x - player.x, self.y - player.y) < (self.radius + player.radius):
            return True

        return False

    def find_path(self, start_col, start_row, target_col, target_row, game_map):
        """Алгоритм A* для поиска пути по сетке."""
        # Если старт и цель в одной клетке
        if start_col == target_col and start_row == target_row:
            return [(target_col * TILE + TILE // 2, target_row * TILE + TILE // 2)]

        open_list = []
        closed_list = set()

        start_node = (start_col, start_row)
        goal_node = (target_col, target_row)

        # heapq: (F, G, H, (col, row), parent)
        heapq.heappush(open_list, (0, 0, 0, start_node, None))

        came_from = {}
        g_score = {start_node: 0}
        f_score = {start_node: 0}

        while open_list:
            _, current_g, _, current_node, parent = heapq.heappop(open_list)
            current_col, current_row = current_node

            if parent is not None:
                came_from[current_node] = parent

            if current_node == goal_node:
                break

            closed_list.add(current_node)

            # Проверяем соседей (вверх, вниз, влево, вправо)
            for d_col, d_row in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                neighbor = (current_col + d_col, current_row + d_row)

                if neighbor in closed_list:
                    continue

                # Проверяем, можно ли туда идти
                if not game_map.is_walkable(neighbor[0], neighbor[1]):
                    continue

                tentative_g = g_score[current_node] + 1

                if tentative_g < g_score.get(neighbor, float('inf')):
                    came_from[neighbor] = current_node
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + abs(neighbor[0] - goal_node[0]) + abs(neighbor[1] - goal_node[1])

                    heapq.heappush(open_list, (f_score[neighbor], tentative_g, 0, neighbor, current_node))

        # Восстанавливаем путь
        path = []
        current = goal_node
        while current in came_from:
            col, row = current
            # Добавляем центр клетки
            path.append((col * TILE + TILE // 2, row * TILE + TILE // 2))
            current = came_from[current]

        path.reverse()
        return path

    def draw(self, screen, camera_x, camera_y):
        if not self.alive:
            return

        screen_x = int(self.x - camera_x)
        screen_y = int(self.y - camera_y)

        pygame.draw.circle(screen, (0, 200, 0), (screen_x, screen_y), self.radius)
        pygame.draw.circle(screen, (255, 0, 0), (screen_x - 4, screen_y - 4), 2)
        pygame.draw.circle(screen, (255, 0, 0), (screen_x + 4, screen_y - 4), 2)


class Enemies:
    def __init__(self, game_map):
        self.zombies = []
        for position in game_map.zombie_positions:
            self.zombies.append(Zombie(position[0], position[1]))

    def update(self, player, game_map):
        caught = False
        for zombie in self.zombies:
            if zombie.update(player, game_map):
                caught = True
        self.zombies = [z for z in self.zombies if z.alive]
        return caught

    def draw(self, screen, camera_x, camera_y):
        for zombie in self.zombies:
            zombie.draw(screen, camera_x, camera_y)
