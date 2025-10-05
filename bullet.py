import pygame
import math
from constants import *

class PlayerBullet:
    def __init__(self, x, y, angle, bullet_type):
        self.x = x
        self.y = y
        self.angle = angle  # Angle in degrees for spread
        self.bullet_type = bullet_type
        self.speed = BULLET_SPEED

        # Calculate velocity based on angle
        angle_rad = math.radians(angle)
        self.vx = math.sin(angle_rad) * self.speed
        self.vy = -self.speed  # Always move upward

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt

    def is_off_screen(self):
        return self.y < -20 or self.x < -20 or self.x > SCREEN_WIDTH + 20

    def get_rect(self):
        if self.bullet_type == "TANK":
            return pygame.Rect(self.x - 4, self.y - 8, 8, 16)
        else:
            return pygame.Rect(self.x - 3, self.y - 3, 6, 6)

    def draw(self, screen, camera_y=0):
        # Convert world coordinates to screen coordinates
        screen_y = self.y - camera_y

        if self.bullet_type == "TANK":
            # Blue rectangle laser
            pygame.draw.rect(screen, BULLET_PLAYER, (self.x - 4, screen_y - 8, 8, 16))
        else:
            # Orange circle
            pygame.draw.circle(screen, BULLET_PLAYER, (int(self.x), int(screen_y)), 3)


class EnemyBullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = ENEMY_BULLET_SPEED

    def update(self, dt):
        self.y += self.speed * dt

    def is_off_screen(self):
        return self.y > SCREEN_HEIGHT + 20

    def get_rect(self):
        return pygame.Rect(self.x - 5, self.y - 5, 10, 10)

    def draw(self, screen, camera_y=0):
        # Convert world coordinates to screen coordinates
        screen_y = self.y - camera_y
        # Small red circle
        pygame.draw.circle(screen, BULLET_ENEMY, (int(self.x), int(screen_y)), 5)
