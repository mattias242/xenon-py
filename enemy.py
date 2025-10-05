import pygame
import math
import random
from constants import *
from bullet import EnemyBullet

class Enemy:
    def __init__(self, x, y, enemy_type):
        self.x = x
        self.y = y
        self.enemy_type = enemy_type
        self.time_alive = 0
        self.shoot_timer = 0
        self.is_dead = False

        # Set properties based on type
        if enemy_type == "GROUND":
            self.speed = ENEMY_GROUND_SPEED
            self.color = ENEMY_GROUND
            self.vulnerable_to = ["TANK"]
            self.points = POINTS_GROUND
            self.shoot_interval = random.uniform(2.0, 3.0)
        elif enemy_type == "AIR":
            self.speed = ENEMY_AIR_SPEED
            self.color = ENEMY_AIR
            self.vulnerable_to = ["AIRCRAFT"]
            self.points = POINTS_AIR
            self.shoot_interval = random.uniform(1.0, 2.0)
        else:  # MIXED
            self.speed = ENEMY_MIXED_SPEED
            self.color = ENEMY_MIXED
            self.vulnerable_to = ["TANK", "AIRCRAFT"]
            self.points = POINTS_MIXED
            self.shoot_interval = random.uniform(1.5, 2.5)

    def update(self, dt):
        self.time_alive += dt
        self.shoot_timer += dt

        # Enemies are stationary in world space - only do horizontal movement patterns
        if self.enemy_type == "GROUND":
            # Ground enemies don't move (stationary on ground)
            pass
        elif self.enemy_type == "AIR":
            # Air enemies do sine wave horizontally
            self.x += math.sin(self.time_alive * 3) * 100 * dt
        else:  # MIXED
            # Mixed enemies zigzag horizontally
            self.x += math.sin(self.time_alive * 5) * 60 * dt

        # Clamp to screen edges
        self.x = max(15, min(SCREEN_WIDTH - 15, self.x))

    def shoot(self):
        if self.shoot_timer >= self.shoot_interval:
            self.shoot_timer = 0
            self.shoot_interval = random.uniform(1.0, 3.0)  # Reset with new interval
            return EnemyBullet(self.x, self.y + 15)
        return None

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT + 30

    def can_be_hit_by(self, weapon_type):
        return weapon_type in self.vulnerable_to

    def get_rect(self):
        if self.enemy_type == "GROUND":
            return pygame.Rect(self.x - 17, self.y - 12, 35, 25)
        elif self.enemy_type == "AIR":
            return pygame.Rect(self.x - 15, self.y - 15, 30, 30)
        else:  # MIXED
            return pygame.Rect(self.x - 15, self.y - 15, 30, 30)

    def draw(self, screen, camera_y=0):
        # Convert world coordinates to screen coordinates
        screen_y = self.y - camera_y

        if self.enemy_type == "GROUND":
            # Brown rectangle
            pygame.draw.rect(screen, self.color, (self.x - 17, screen_y - 12, 35, 25))
        elif self.enemy_type == "AIR":
            # Cyan circle
            pygame.draw.circle(screen, self.color, (int(self.x), int(screen_y)), 15)
        else:  # MIXED - hexagon
            # Draw hexagon
            points = []
            for i in range(6):
                angle = math.radians(60 * i)
                px = self.x + 15 * math.cos(angle)
                py = screen_y + 15 * math.sin(angle)
                points.append((px, py))
            pygame.draw.polygon(screen, self.color, points)


class GroundEnemy(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, "GROUND")


class AirEnemy(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, "AIR")


class MixedEnemy(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, "MIXED")
