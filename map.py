import pygame
import random
from constants import *

class Building:
    def __init__(self, x, y, width, height, color):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.color = color
        # Pre-generate window positions and colors (don't randomize each frame!)
        self.windows = []
        for wy in range(10, height - 10, 20):
            for wx in range(10, width - 10, 15):
                window_color = (200, 200, 100) if random.random() > 0.3 else (50, 50, 50)
                self.windows.append((wx, wy, window_color))

    def draw(self, screen, camera_y):
        # Draw relative to camera position
        screen_y = self.y - camera_y

        # Only draw if visible on screen
        if -self.height < screen_y < SCREEN_HEIGHT + self.height:
            pygame.draw.rect(screen, self.color, (self.x, screen_y, self.width, self.height))
            # Add windows (using pre-generated positions)
            for wx, wy, window_color in self.windows:
                pygame.draw.rect(screen, window_color, (self.x + wx, screen_y + wy, 8, 12))

class GroundTile:
    def __init__(self, y, pattern):
        self.y = y
        self.pattern = pattern  # 'road', 'grass', 'concrete'
        # Pre-generate grass detail positions (don't randomize each frame!)
        self.grass_details = []
        if pattern == 'grass':
            for _ in range(10):
                gx = random.randint(0, SCREEN_WIDTH)
                gy = random.randint(0, 50)
                self.grass_details.append((gx, gy))

    def draw(self, screen, camera_y):
        screen_y = self.y - camera_y

        if -50 < screen_y < SCREEN_HEIGHT + 50:
            if self.pattern == 'road':
                # Dark road
                pygame.draw.rect(screen, (40, 40, 40), (0, screen_y, SCREEN_WIDTH, 50))
                # Road markings
                for x in range(0, SCREEN_WIDTH, 100):
                    pygame.draw.rect(screen, (200, 200, 0), (x + SCREEN_WIDTH // 2 - 5, screen_y + 20, 40, 10))
            elif self.pattern == 'grass':
                # Green grass
                pygame.draw.rect(screen, (20, 80, 20), (0, screen_y, SCREEN_WIDTH, 50))
                # Grass details (using pre-generated positions)
                for gx, gy in self.grass_details:
                    pygame.draw.circle(screen, (30, 90, 30), (gx, int(screen_y + gy)), 2)
            elif self.pattern == 'concrete':
                # Gray concrete
                pygame.draw.rect(screen, (60, 60, 60), (0, screen_y, SCREEN_WIDTH, 50))

class EnemySpawn:
    def __init__(self, x, y, enemy_type):
        self.x = x
        self.y = y
        self.enemy_type = enemy_type
        self.spawned = False

class GameMap:
    def __init__(self):
        self.buildings = []
        self.ground_tiles = []
        self.enemy_spawns = []
        self.map_length = 5000  # Total map length in pixels

        self.generate_map()

    def generate_map(self):
        # Generate ground pattern
        patterns = ['road', 'grass', 'concrete']
        for y in range(0, self.map_length, 50):
            pattern = random.choice(patterns)
            self.ground_tiles.append(GroundTile(y, pattern))

        # Generate buildings along the sides
        building_colors = [(80, 80, 80), (100, 100, 100), (70, 70, 90), (90, 70, 70)]

        for y in range(100, self.map_length, 200):
            # Left side building
            if random.random() > 0.3:
                width = random.randint(60, 120)
                height = random.randint(100, 250)
                color = random.choice(building_colors)
                self.buildings.append(Building(10, y, width, height, color))

            # Right side building
            if random.random() > 0.3:
                width = random.randint(60, 120)
                height = random.randint(100, 250)
                color = random.choice(building_colors)
                self.buildings.append(Building(SCREEN_WIDTH - width - 10, y, width, height, color))

        # Generate enemy spawn points
        from enemy import GroundEnemy, AirEnemy, MixedEnemy
        enemy_types = [GroundEnemy, AirEnemy, MixedEnemy]

        for y in range(300, self.map_length, 150):
            x = random.randint(150, SCREEN_WIDTH - 150)
            enemy_type = random.choice(enemy_types)
            self.enemy_spawns.append(EnemySpawn(x, y, enemy_type))

    def draw(self, screen, camera_y):
        # Draw ground tiles first
        for tile in self.ground_tiles:
            tile.draw(screen, camera_y)

        # Draw buildings
        for building in self.buildings:
            building.draw(screen, camera_y)

    def get_spawns_in_range(self, camera_y):
        """Return enemy spawns that are now visible and haven't spawned yet"""
        spawns = []
        spawn_range = camera_y + SCREEN_HEIGHT + 100  # Spawn slightly ahead

        for spawn in self.enemy_spawns:
            if not spawn.spawned and spawn.y < spawn_range and spawn.y > camera_y - 100:
                spawn.spawned = True
                spawns.append(spawn)

        return spawns

    def reset(self):
        """Reset spawn flags for new game"""
        for spawn in self.enemy_spawns:
            spawn.spawned = False
