import pygame
import random
import math
from constants import *

class Particle:
    def __init__(self, x, y, color, velocity_x, velocity_y, lifetime):
        self.x = x
        self.y = y
        self.color = color
        self.vx = velocity_x
        self.vy = velocity_y
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.alpha = 255

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.lifetime -= dt
        # Fade out over time
        self.alpha = int(255 * (self.lifetime / self.max_lifetime))

    def is_dead(self):
        return self.lifetime <= 0

    def draw(self, screen):
        if self.lifetime > 0:
            # Create surface with alpha
            s = pygame.Surface((6, 6), pygame.SRCALPHA)
            color_with_alpha = (*self.color[:3], self.alpha)
            pygame.draw.circle(s, color_with_alpha, (3, 3), 3)
            screen.blit(s, (self.x - 3, self.y - 3))


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def create_explosion(self, x, y, color=PARTICLE_EXPLOSION):
        # Create 15-20 particles radiating outward
        num_particles = random.randint(15, 20)
        for i in range(num_particles):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 150)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            lifetime = random.uniform(0.3, 0.8)
            # Vary colors for explosion effect
            if color == PARTICLE_EXPLOSION:
                colors = [(255, 165, 0), (255, 140, 0), (255, 69, 0)]
                particle_color = random.choice(colors)
            else:
                particle_color = color
            self.particles.append(Particle(x, y, particle_color, vx, vy, lifetime))

    def create_muzzle_flash(self, x, y):
        # Create 5 particles forward
        for i in range(5):
            vx = random.uniform(-20, 20)
            vy = random.uniform(-200, -100)
            lifetime = random.uniform(0.1, 0.3)
            color = random.choice([BULLET_PLAYER, (255, 255, 255)])
            self.particles.append(Particle(x, y, color, vx, vy, lifetime))

    def create_hit_sparks(self, x, y):
        # Create 8 particles in random directions
        for i in range(8):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(80, 120)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            lifetime = random.uniform(0.2, 0.5)
            self.particles.append(Particle(x, y, (255, 255, 0), vx, vy, lifetime))

    def create_smoke(self, x, y, count=1):
        # Create smoke particles (gray, slow upward drift)
        for i in range(count):
            vx = random.uniform(-20, 20)
            vy = random.uniform(-30, -10)  # Drift upward
            lifetime = random.uniform(0.5, 1.0)
            gray = random.randint(80, 120)
            color = (gray, gray, gray)
            self.particles.append(Particle(x + random.uniform(-10, 10), y, color, vx, vy, lifetime))

    def update_all(self, dt):
        # Update all particles and remove dead ones
        for particle in self.particles[:]:
            particle.update(dt)
            if particle.is_dead():
                self.particles.remove(particle)

    def draw_all(self, screen):
        for particle in self.particles:
            particle.draw(screen)


class Star:
    def __init__(self):
        self.x = random.randint(0, SCREEN_WIDTH)
        self.y = random.randint(0, SCREEN_HEIGHT)
        self.speed = random.randint(20, 60)
        self.brightness = random.randint(100, 255)

    def update(self, dt):
        self.y += self.speed * dt
        if self.y > SCREEN_HEIGHT:
            self.y = 0
            self.x = random.randint(0, SCREEN_WIDTH)

    def draw(self, screen):
        color = (self.brightness, self.brightness, self.brightness)
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 1)
