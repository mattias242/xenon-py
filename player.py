import pygame
from constants import *

class Player:
    def __init__(self, x, y):
        self.x = x  # Screen x position (horizontal)
        self.y = y  # Screen y position (fixed at bottom)
        self.world_y = 0  # Position in world space
        self.mode = "TANK"  # or "AIRCRAFT"
        self.speed = PLAYER_TANK_SPEED
        self.shields = INITIAL_SHIELDS
        self.invulnerable_time = 0
        self.transform_cooldown = 0
        self.shoot_cooldown = 0

    def update(self, dt, keys, camera_y=0):
        # Update world position based on camera
        self.world_y = camera_y + self.y

        # Movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed * dt

        # Clamp to screen (keep player in bottom quarter)
        self.x = max(20, min(SCREEN_WIDTH - 20, self.x))
        self.y = max(450, min(SCREEN_HEIGHT - 30, self.y))

        # Update cooldowns
        if self.transform_cooldown > 0:
            self.transform_cooldown -= dt
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt
        if self.invulnerable_time > 0:
            self.invulnerable_time -= dt

        # Auto-shoot when SPACE is held (NOT W - that's for scrolling)
        if keys[pygame.K_SPACE]:
            return self.shoot()

        return []

    def transform(self):
        if self.transform_cooldown <= 0:
            self.mode = "AIRCRAFT" if self.mode == "TANK" else "TANK"
            self.transform_cooldown = TRANSFORM_COOLDOWN
            self.speed = PLAYER_AIRCRAFT_SPEED if self.mode == "AIRCRAFT" else PLAYER_TANK_SPEED

    def shoot(self):
        from bullet import PlayerBullet

        if self.shoot_cooldown <= 0:
            bullets = []
            if self.mode == "TANK":
                # Single powerful straight laser (use world coordinates)
                self.shoot_cooldown = TANK_FIRE_RATE
                bullets.append(PlayerBullet(self.x, self.world_y - 30, 0, "TANK"))
            else:
                # Three-way spread shot (use world coordinates)
                self.shoot_cooldown = AIRCRAFT_FIRE_RATE
                bullets.append(PlayerBullet(self.x, self.world_y - 20, 0, "AIRCRAFT"))      # Center
                bullets.append(PlayerBullet(self.x - 10, self.world_y - 15, -15, "AIRCRAFT"))  # Left
                bullets.append(PlayerBullet(self.x + 10, self.world_y - 15, 15, "AIRCRAFT"))   # Right
            return bullets
        return []

    def take_damage(self):
        if self.invulnerable_time <= 0:
            self.shields -= 1
            self.invulnerable_time = INVULNERABLE_TIME
            return True
        return False

    def is_dead(self):
        return self.shields <= 0

    def get_rect(self):
        # Return rect in world coordinates for collision detection
        return pygame.Rect(self.x - 20, self.world_y - 15, 40, 30)

    def draw(self, screen):
        # Blink when invulnerable
        if self.invulnerable_time > 0:
            alpha = int(255 * (0.5 + 0.5 * (self.invulnerable_time % 0.2) / 0.2))
            if alpha < 100:
                return  # Skip drawing for blink effect

        if self.mode == "TANK":
            # Draw tank body
            pygame.draw.rect(screen, PLAYER_TANK, (self.x - 20, self.y - 15, 40, 30))
            # Draw barrel
            pygame.draw.rect(screen, (50, 50, 50), (self.x - 3, self.y - 25, 6, 15))
        else:
            # Draw aircraft (triangle)
            points = [
                (self.x, self.y - 15),
                (self.x - 20, self.y + 15),
                (self.x + 20, self.y + 15)
            ]
            pygame.draw.polygon(screen, PLAYER_AIRCRAFT, points)
