import pygame
import random
import json
import os
from constants import *
from player import Player
from enemy import GroundEnemy, AirEnemy, MixedEnemy
from particle import ParticleSystem, Star
from map import GameMap

class GameState:
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Xenon")
        self.clock = pygame.time.Clock()
        self.running = True
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.large_font = pygame.font.Font(None, 72)

        # Game state
        self.state = GameState.MENU
        self.score = 0
        self.high_scores = self.load_high_scores()

        # Game objects (initialized in start_game)
        self.player = None
        self.enemies = []
        self.player_bullets = []
        self.enemy_bullets = []
        self.particles = ParticleSystem()
        self.stars = [Star() for _ in range(100)]
        self.game_map = GameMap()

        # Camera
        self.camera_y = 0
        self.scroll_speed = 100  # pixels per second

        # Death animation
        self.death_timer = 0
        self.is_dying = False

        # Timers
        self.difficulty_level = 0

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000.0
            self.handle_events()

            if self.state == GameState.MENU:
                self.update_menu(dt)
            elif self.state == GameState.PLAYING:
                self.update(dt)
            elif self.state == GameState.GAME_OVER:
                self.update_game_over(dt)

            self.render()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.state == GameState.MENU:
                    if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.start_game()
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_t:
                        self.player.transform()
                elif self.state == GameState.GAME_OVER:
                    if event.key == pygame.K_r or event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        self.start_game()
                    elif event.key == pygame.K_m:
                        self.state = GameState.MENU

    def update(self, dt):
        keys = pygame.key.get_pressed()

        # Handle death animation
        if self.is_dying:
            self.death_timer += dt
            self.particles.update_all(dt)

            # Continue explosion effects
            if int(self.death_timer * 10) % 3 == 0:
                self.particles.create_explosion(self.player.x, self.player.y)

            if self.death_timer >= 5.0:  # 5 second death animation
                self.state = GameState.GAME_OVER
                self.save_high_score()
                self.is_dying = False
            return

        # Update player and get new bullets
        new_bullets = self.player.update(dt, keys, self.camera_y)
        if new_bullets:
            self.player_bullets.extend(new_bullets)
            # Limit bullets
            if len(self.player_bullets) > MAX_PLAYER_BULLETS:
                self.player_bullets = self.player_bullets[-MAX_PLAYER_BULLETS:]

        # Scroll camera (move forward automatically)
        self.camera_y += self.scroll_speed * dt

        # Allow player to move up to scroll faster
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.camera_y += 50 * dt  # Extra scroll speed when moving up

        # Update stars (scroll with camera)
        for star in self.stars:
            star.update(dt)

        # Spawn enemies from map
        spawns = self.game_map.get_spawns_in_range(self.camera_y)
        for spawn in spawns:
            if len(self.enemies) < MAX_ENEMIES:
                self.enemies.append(spawn.enemy_type(spawn.x, spawn.y))

        # Update enemies (relative to camera)
        for enemy in self.enemies[:]:
            enemy.update(dt)
            # Remove if off screen (behind camera)
            if enemy.y < self.camera_y - 100 or enemy.y > self.camera_y + SCREEN_HEIGHT + 100:
                self.enemies.remove(enemy)
            else:
                # Enemy shooting
                bullet = enemy.shoot()
                if bullet:
                    self.enemy_bullets.append(bullet)

        # Update bullets
        for bullet in self.player_bullets[:]:
            bullet.update(dt)
            if bullet.y < self.camera_y - 50 or bullet.y > self.camera_y + SCREEN_HEIGHT + 50:
                self.player_bullets.remove(bullet)

        for bullet in self.enemy_bullets[:]:
            bullet.update(dt)
            if bullet.y < self.camera_y - 50 or bullet.y > self.camera_y + SCREEN_HEIGHT + 50:
                self.enemy_bullets.remove(bullet)

        # Update particles
        self.particles.update_all(dt)

        # Check collisions
        self.check_collisions()

        # Update difficulty based on distance traveled
        new_difficulty = int(self.camera_y) // 1000
        if new_difficulty > self.difficulty_level:
            self.difficulty_level = new_difficulty
            self.scroll_speed += 10  # Gradually increase scroll speed

        # Check game over
        if self.player.is_dead():
            self.is_dying = True
            self.death_timer = 0
            # Create initial massive explosion
            for _ in range(50):
                self.particles.create_explosion(self.player.x, self.player.y)


    def check_collisions(self):
        # Player bullets hitting enemies
        for bullet in self.player_bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.get_rect().colliderect(enemy.get_rect()):
                    # Check if bullet can hit this enemy type
                    if enemy.can_be_hit_by(bullet.bullet_type):
                        self.player_bullets.remove(bullet)
                        self.enemies.remove(enemy)
                        self.score += enemy.points
                        self.particles.create_explosion(enemy.x, enemy.y)
                        break

        # Enemy bullets hitting player
        for bullet in self.enemy_bullets[:]:
            if bullet.get_rect().colliderect(self.player.get_rect()):
                if self.player.take_damage():
                    self.enemy_bullets.remove(bullet)
                    self.particles.create_hit_sparks(self.player.x, self.player.y)
                    break

        # Enemies colliding with player
        for enemy in self.enemies[:]:
            if enemy.get_rect().colliderect(self.player.get_rect()):
                if self.player.take_damage():
                    self.enemies.remove(enemy)
                    self.particles.create_explosion(enemy.x, enemy.y)

    def render(self):
        # Fill background
        self.screen.fill(BACKGROUND)

        # Draw stars
        for star in self.stars:
            star.draw(self.screen)

        if self.state == GameState.MENU:
            self.draw_menu()
        elif self.state == GameState.PLAYING:
            # Draw the scrolling map
            self.game_map.draw(self.screen, self.camera_y)

            # Draw enemy bullets (world space)
            for bullet in self.enemy_bullets:
                bullet.draw(self.screen, self.camera_y)

            # Draw enemies (world space)
            for enemy in self.enemies:
                enemy.draw(self.screen, self.camera_y)

            # Draw player bullets (world space)
            for bullet in self.player_bullets:
                bullet.draw(self.screen, self.camera_y)

            # Draw player (screen space - always at bottom)
            if self.player:
                self.player.draw(self.screen)

                # Draw damage effects
                if self.player.shields == 2:
                    # Light smoke
                    if random.random() > 0.7:
                        self.particles.create_smoke(self.player.x, self.player.y, 1)
                elif self.player.shields == 1:
                    # Heavy smoke and sparks
                    if random.random() > 0.5:
                        self.particles.create_smoke(self.player.x, self.player.y, 3)
                    if random.random() > 0.8:
                        self.particles.create_hit_sparks(self.player.x, self.player.y)

            # Draw particles
            self.particles.draw_all(self.screen)

            # Draw UI
            self.draw_ui()
        elif self.state == GameState.GAME_OVER:
            # Draw the map in background
            self.game_map.draw(self.screen, self.camera_y)

            # Draw particles
            self.particles.draw_all(self.screen)

            # Draw game over screen
            self.draw_game_over()

        pygame.display.flip()

    def draw_ui(self):
        # Score (top-left)
        score_text = self.font.render(f"Score: {self.score:05d}", True, UI_TEXT)
        self.screen.blit(score_text, (10, 10))

        # High score (top-right)
        if self.high_scores:
            high_score_text = self.small_font.render(f"High: {self.high_scores[0]:05d}", True, UI_TEXT)
            self.screen.blit(high_score_text, (SCREEN_WIDTH - 150, 15))

        # Shields (hearts below score)
        if self.player:
            for i in range(self.player.shields):
                pygame.draw.circle(self.screen, (255, 0, 0), (20 + i * 30, 50), 10)

            # Mode indicator (bottom-center)
            mode_text = self.font.render(self.player.mode, True, UI_TEXT)
            mode_rect = mode_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(mode_text, mode_rect)

            # Transform cooldown bar
            if self.player.transform_cooldown > 0:
                bar_x = SCREEN_WIDTH // 2 - 50
                bar_y = SCREEN_HEIGHT - 50
                bar_width = int((self.player.transform_cooldown / TRANSFORM_COOLDOWN) * 100)
                pygame.draw.rect(self.screen, (100, 100, 100), (bar_x, bar_y, 100, 10))
                pygame.draw.rect(self.screen, (0, 255, 0), (bar_x, bar_y, bar_width, 10))

    def update_menu(self, dt):
        # Just update stars for background animation
        for star in self.stars:
            star.update(dt)

    def update_game_over(self, dt):
        # Update particles for visual effect
        self.particles.update_all(dt)

    def draw_menu(self):
        # Title
        title_text = self.large_font.render("XENON", True, UI_TEXT)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title_text, title_rect)

        # Instructions
        instructions = [
            "CONTROLS:",
            "LEFT/RIGHT or A/D - Move horizontally",
            "UP or W - Scroll faster",
            "SPACE - Shoot",
            "T - Transform (Tank/Aircraft)",
            "",
            "Tank: Slow, powerful shots vs ground enemies",
            "Aircraft: Fast, spread shots vs air enemies",
            "",
            "Map scrolls automatically. Destroy enemies as you pass!",
            "",
            "Press SPACE or ENTER to Start"
        ]

        y_offset = 250
        for line in instructions:
            if line == "CONTROLS:":
                text = self.font.render(line, True, UI_TEXT)
            elif line == "":
                y_offset += 10
                continue
            else:
                text = self.small_font.render(line, True, UI_TEXT)

            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            self.screen.blit(text, text_rect)
            y_offset += 30

        # High scores
        if self.high_scores:
            y_offset += 20
            high_score_title = self.font.render("HIGH SCORES", True, UI_TEXT)
            title_rect = high_score_title.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            self.screen.blit(high_score_title, title_rect)
            y_offset += 40

            for i, score in enumerate(self.high_scores[:5]):
                score_text = self.small_font.render(f"{i+1}. {score:05d}", True, UI_TEXT)
                score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(score_text, score_rect)
                y_offset += 25

    def draw_game_over(self):
        # Game over text
        game_over_text = self.large_font.render("GAME OVER", True, UI_TEXT)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(game_over_text, game_over_rect)

        # Final score
        final_score_text = self.font.render(f"Final Score: {self.score:05d}", True, UI_TEXT)
        final_score_rect = final_score_text.get_rect(center=(SCREEN_WIDTH // 2, 250))
        self.screen.blit(final_score_text, final_score_rect)

        # Check if high score
        if self.high_scores and self.score >= self.high_scores[0]:
            new_high_text = self.font.render("NEW HIGH SCORE!", True, (255, 215, 0))
            new_high_rect = new_high_text.get_rect(center=(SCREEN_WIDTH // 2, 300))
            self.screen.blit(new_high_text, new_high_rect)

        # High scores
        if self.high_scores:
            y_offset = 350
            high_score_title = self.font.render("HIGH SCORES", True, UI_TEXT)
            title_rect = high_score_title.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            self.screen.blit(high_score_title, title_rect)
            y_offset += 40

            for i, score in enumerate(self.high_scores[:3]):
                score_text = self.small_font.render(f"{i+1}. {score:05d}", True, UI_TEXT)
                score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
                self.screen.blit(score_text, score_rect)
                y_offset += 25

        # Restart instructions
        y_offset = SCREEN_HEIGHT - 60
        restart_text = self.small_font.render("SPACE/ENTER - Play Again    M - Menu", True, UI_TEXT)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
        self.screen.blit(restart_text, restart_rect)

    def start_game(self):
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)
        self.enemies = []
        self.player_bullets = []
        self.enemy_bullets = []
        self.particles = ParticleSystem()
        self.score = 0
        self.state = GameState.PLAYING
        self.difficulty_level = 0
        self.camera_y = 0
        self.scroll_speed = 100
        self.death_timer = 0
        self.is_dying = False
        self.game_map.reset()

    def load_high_scores(self):
        try:
            if os.path.exists('high_scores.json'):
                with open('high_scores.json', 'r') as f:
                    scores = json.load(f)
                    return sorted(scores, reverse=True)
            return []
        except:
            return []

    def save_high_score(self):
        scores = self.high_scores.copy()
        scores.append(self.score)
        scores = sorted(scores, reverse=True)[:10]  # Keep top 10
        self.high_scores = scores

        try:
            with open('high_scores.json', 'w') as f:
                json.dump(scores, f)
        except:
            pass
