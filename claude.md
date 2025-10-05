# Xenon Graphics Game - Python/Pygame Implementation

## Project Overview
Create a graphical version of the classic Amiga game Xenon using Python and Pygame. The game should be a native desktop application with proper 2D graphics, sprites, smooth gameplay, and no IDE required - just Python and any text editor.

## Technical Requirements

### Language & Platform
- Python 3.9+
- Pygame 2.5+ for 2D graphics and game logic
- Cross-platform (macOS, Linux, Windows)
- No Xcode or special IDE required

### Installation
```bash
# Install Python (if not already installed)
brew install python3  # macOS
# or download from python.org

# Install Pygame
pip3 install pygame

# Verify installation
python3 -c "import pygame; print(pygame.ver)"
```

### Core Game Mechanics

#### 1. Player Ship
- Player starts in TANK mode at the bottom of the screen
- Can transform between TANK and AIRCRAFT modes (press T)
- Smooth animated transformation with particle effect
- TANK mode: slower horizontal movement (200 px/sec), stronger ground weapons
- AIRCRAFT mode: faster horizontal movement (350 px/sec), air weapons with spread
- Visual differences:
  - Tank: Tracked vehicle sprite (brown/gray, 40x30px, compact, barrel on top)
  - Aircraft: Sleek fighter sprite (silver/blue, 40x30px, wider, wings visible)
- Progressive damage effects:
  - 3 shields: Normal operation
  - 2 shields: Light smoke trail
  - 1 shield: Heavy smoke and sparks
  - 0 shields: 5-second massive explosion animation before game over

#### 2. Movement & Scrolling
- LEFT/RIGHT arrow keys or A/D for horizontal movement
- Player confined to bottom quarter of screen (y > 450)
- UP arrow or W key to scroll map faster (boost forward speed)
- Map scrolls automatically upward (vertical scrolling shooter)
- Smooth movement with delta time
- Keyboard hold for continuous movement
- Stop at screen edges (no wrapping)

#### 3. Shooting
- Press SPACE to shoot
- Auto-fire when key held down (controlled by fire rate)
- TANK shoots: Single powerful straight laser (blue rectangles, 8x16px)
- AIRCRAFT shoots: Three-way spread shot (orange circles, 6x6px)
- Bullets use world coordinates (travel with map)
- Fire rate: 0.2 sec cooldown (tank), 0.125 sec cooldown (aircraft)
- Simple particle effect on shooting (small colored circles)

#### 4. Scrolling Map
- 5000-pixel vertical map with procedurally generated terrain
- Ground texture patterns: road, grass, concrete (50px tiles)
- Buildings on sides with windows (various heights and colors)
- Camera scrolls at 100 px/sec (increases with difficulty)
- Enemies positioned on map, appear as camera scrolls past
- All map elements pre-generated (no flickering)

#### 5. Enemies
- Enemies placed at fixed positions on the map (not spawned from top)
- Appear naturally as map scrolls past their position
- Stationary in world space (move with horizontal patterns only)
- Enemy types with distinct colored sprites:
  - **Ground Enemy**: Brown rectangle (35x25px), stationary on ground
    - Only vulnerable to TANK mode weapons
    - Shoots red bullets every 2-3 seconds
  - **Air Enemy**: Cyan circle (30px diameter), sine wave horizontal movement
    - Only vulnerable to AIRCRAFT mode weapons
    - Shoots red bullets every 1-2 seconds
  - **Mixed Enemy**: Yellow hexagon (30x30px), zigzag horizontal movement
    - Vulnerable to both weapon types
    - Shoots red bullets every 1.5-2.5 seconds
- Death animation: Expanding circle with particles
- Enemy bullets: Small red circles (5px diameter)

#### 5. Power-ups
- Spawn every 15-20 seconds at random X position
- Pulse animation (scale between 0.9 and 1.1)
- Float down slowly (50 px/sec) with gentle rotation
- Types (colored shapes with icons/letters):
  - **Speed Boost**: Yellow star with "S" (20x20px) - increase movement speed 25%
  - **Shield**: Green heart with "H" (20x20px) - add 1 shield point (max 5)
  - **Weapon Upgrade**: Red star with "W" (20x20px) - reduce fire cooldown 20%
  - **Transform Boost**: Cyan clock with "T" (20x20px) - reduce transform cooldown 50%
- Collection effect: Particle burst (20 particles)

#### 6. Collision Detection
- Use pygame.Rect for collision detection (rect.colliderect())
- Bullet hits enemy: 
  - Enemy destroyed with explosion animation
  - +10 points (ground), +15 points (air), +12 points (mixed)
  - Screen shake (5px for 0.2 seconds)
  - Explosion sound
- Enemy bullet hits player: 
  - Lose 1 shield
  - Invulnerable for 1.5 seconds (alpha blinking)
  - Hit particle effect
  - Hit sound
- Enemy collision with player: 
  - Lose 1 shield
  - Enemy destroyed
  - Larger explosion
- Player starts with 3 shields
- Game over when shields reach 0

#### 7. Scoring & UI
- Score displayed at top-left (white text, 36px font)
- High score displayed at top-right (24px font)
- Shield hearts (graphical) at top-left below score
- Current mode indicator at bottom-center with cooldown bar
- High score tracking (persistent via JSON file)
- Top 10 scores saved to high_scores.json
- Difficulty increases every 1000 pixels traveled:
  - Scroll speed increases by 10 px/sec
  - More challenging enemy placements
- Game states: MENU → PLAYING → GAME_OVER
- Menu shows controls, high scores, and instructions
- Game over shows final score, high scores, restart option

### Game Structure

#### Project Type
- Python package/script
- Main window size: 800x600 pixels
- Windowed mode (fullscreen toggle optional)
- Run directly with `python3 main.py`

#### Directory Structure
```
xenon_game/
├── main.py                 # Entry point and game loop
├── game.py                 # Main game class with state management
├── player.py              # Player ship class
├── enemy.py               # Enemy classes (GroundEnemy, AirEnemy, MixedEnemy)
├── bullet.py              # Bullet classes (PlayerBullet, EnemyBullet)
├── particle.py            # Particle effects system (explosions, smoke, sparks)
├── map.py                 # Scrolling map with buildings and ground tiles
├── constants.py           # Game constants (colors, sizes, speeds)
├── CLAUDE.md              # Project documentation
├── high_scores.json       # Persistent high score storage (auto-generated)
└── assets/                # Asset folder (optional, for future enhancements)
    ├── sounds/            # Sound effects (optional)
    └── sprites/           # Sprite images (optional, currently using shapes)
```

#### Core Files Description

**main.py** - Entry point that initializes Pygame and runs the game

**game.py** - Main game class managing three states:
- MENU: Shows title, instructions, controls, and high scores
- PLAYING: Active gameplay with scrolling map
- GAME_OVER: Shows final score, high scores, and restart options

**map.py** - Scrolling map system with procedurally generated terrain (5000 pixels):
- Buildings on sides with pre-generated windows
- Ground tiles with patterns (road, grass, concrete)
- Enemy spawn points positioned throughout

**player.py** - Player ship that stays at bottom of screen, moves horizontally, shoots, and transforms between modes

**enemy.py** - Three enemy types positioned on the map:
- GroundEnemy (stationary, TANK-only)
- AirEnemy (sine wave, AIRCRAFT-only)
- MixedEnemy (zigzag, both)

**bullet.py** - Player and enemy bullets using world coordinates

**particle.py** - Visual effects: explosions, smoke, sparks, muzzle flash, background stars

**constants.py** - Game configuration (colors, speeds, sizes)

#### Game Flow

1. **Menu Screen**: Press SPACE/ENTER to start
2. **Gameplay**: Map auto-scrolls upward, enemies appear, shoot and dodge
3. **Death Animation**: 5-second explosion sequence
4. **Game Over**: View score, high scores; press SPACE to restart or M for menu

### Visual Design

#### Color Scheme
- Background: Dark blue/black space
- Player Tank: Brown/tan with gray barrel
- Player Aircraft: Silver/gray triangle
- Ground Enemy: Dark red rectangle
- Air Enemy: Cyan circle
- Mixed Enemy: Orange hexagon
- Player Bullets: Bright blue
- Enemy Bullets: Red-orange
- UI Text: White

#### Visual Elements
All sprites drawn as simple geometric shapes using Pygame:
- **Tank**: Rectangle body with barrel on top
- **Aircraft**: Triangle/delta wing
- **Enemies**: Rectangle (ground), circle (air), hexagon (mixed)
- **Bullets**: Rectangles (tank laser), circles (aircraft shots)
- **Buildings**: Rectangles with pre-generated windows
- **Ground**: Patterned tiles (road, grass, concrete)

#### Particle Effects
Simple particle system with alpha blending:
1. **Explosion**: 15-20 radiating particles (orange/yellow/red)
2. **Smoke**: Gray particles drifting upward (damage effect)
3. **Hit Sparks**: 8 yellow particles (collision effect)
4. **Muzzle Flash**: 5 particles forward (shooting effect)

#### Animations
- Invulnerability: Alpha blinking
- Death: 5-second continuous explosion
- Damage: Progressive smoke and sparks based on shield count

#### UI Layout
Draw order (back to front):
1. Background stars
2. Scrolling map (ground and buildings)
3. Enemy bullets
4. Enemies
5. Player bullets
6. Player
7. Particles
8. UI overlay (score, shields, mode)

# UI Elements
def draw_ui(screen, score, shields, mode, transform_cooldown):
    # Score (top-left)
    font = pygame.font.Font(None, 36)
    score_text = font.render(f"Score: {score:05d}", True, UI_TEXT)
    screen.blit(score_text, (10, 10))
    
    # Shields (hearts)
    for i in range(shields):
        pygame.draw.circle(screen, (255, 0, 0), (10 + i*25, 50), 10)
    
    # Mode indicator (bottom-center)
    mode_text = font.render(mode, True, UI_TEXT)
    screen.blit(mode_text, (350, 560))
    
    # Cooldown bar
    if transform_cooldown > 0:
        bar_width = int((transform_cooldown / 3.0) * 100)
        pygame.draw.rect(screen, (100, 100, 100), (350, 540, 100, 10))
        pygame.draw.rect(screen, (0, 255, 0), (350, 540, bar_width, 10))
```

#### Background
Simple scrolling starfield:
```python
class Star:
    def __init__(self):
        self.x = random.randint(0, 800)
        self.y = random.randint(0, 600)
        self.speed = random.randint(20, 60)
        self.brightness = random.randint(100, 255)
    
    def update(self, dt):
        self.y += self.speed * dt
        if self.y > 600:
            self.y = 0
            self.x = random.randint(0, 800)
    
    def draw(self, screen):
        color = (self.brightness, self.brightness, self.brightness)
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 1)

# Create 100 stars for background
```

### Build & Run Instructions

#### Setup
```bash
# 1. Ensure Python 3.9+ is installed
python3 --version

# 2. Install Pygame
pip3 install pygame

# 3. Create project directory
mkdir xenon_game
cd xenon_game

# 4. Create all Python files (see structure above)
# main.py, game.py, player.py, etc.

# 5. Run the game
python3 main.py
```

#### Alternative: Virtual Environment (Recommended)
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Install Pygame
pip install pygame

# Run game
python main.py

# Deactivate when done
deactivate
```

#### Package the Game (Optional)
```bash
# Install PyInstaller
pip install pyinstaller

# Create standalone executable
pyinstaller --onefile --windowed main.py

# Executable will be in dist/ folder
```

### Dependencies
- Python 3.9+
- Pygame 2.5+ (only external dependency)
- No other libraries required

### Development Tools
- **Text Editor**: VS Code, Sublime Text, Atom, or any text editor
- **Terminal**: For running the game
- **No IDE required**: Just Python + text editor!

### Implementation Notes

1. **Pygame Initialization**: 
```python
import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Xenon")
clock = pygame.time.Clock()
```

2. **Sprite/Shape Rendering**:
```python
# Start with simple shapes (pygame.draw)
# Can later replace with actual image sprites if desired
# Use pygame.draw.rect, .circle, .polygon for all entities

# Example: Player tank
def draw_tank(screen, x, y):
    # Body
    pygame.draw.rect(screen, PLAYER_TANK, (x-20, y-15, 40, 30))
    # Barrel
    pygame.draw.rect(screen, (80, 80, 80), (x-3, y-25, 6, 15))
```

3. **Collision Detection**:
```python
# Create pygame.Rect for each entity
player_rect = pygame.Rect(player.x - 20, player.y - 15, 40, 30)
enemy_rect = pygame.Rect(enemy.x - 17, enemy.y - 12, 35, 25)

# Check collision
if player_rect.colliderect(enemy_rect):
    handle_collision()

# For bullets, store rect in bullet object
bullet.rect = pygame.Rect(bullet.x - 4, bullet.y - 8, 8, 16)
```

4. **Delta Time**:
```python
# In main loop
dt = clock.tick(60) / 1000.0  # Convert milliseconds to seconds

# Use in movement
player.x += player.velocity_x * dt
enemy.y += enemy.speed * dt
```

5. **Audio (Optional)**:
```python
# Load sounds
shoot_sound = pygame.mixer.Sound('assets/sounds/shoot.wav')
explosion_sound = pygame.mixer.Sound('assets/sounds/explosion.wav')

# Play sound
shoot_sound.play()

# Background music
pygame.mixer.music.load('assets/sounds/background.mp3')
pygame.mixer.music.play(-1)  # Loop forever
```

6. **State Management**:
```python
class GameState:
    MENU = 0
    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3

game_state = GameState.PLAYING

# Handle different states
if game_state == GameState.PLAYING:
    update_game(dt)
elif game_state == GameState.PAUSED:
    draw_pause_menu()
```

7. **Object Lists Management**:
```python
# Use lists to manage entities
enemies = []
player_bullets = []
enemy_bullets = []
powerups = []
particles = []

# Update all in loop
for enemy in enemies[:]:  # Copy list to avoid modification issues
    enemy.update(dt)
    if enemy.is_dead or enemy.y > 600:
        enemies.remove(enemy)

# Draw all
for enemy in enemies:
    enemy.draw(screen)
```

8. **Transform Mechanic**:
```python
class Player:
    def __init__(self):
        self.mode = "TANK"  # or "AIRCRAFT"
        self.transform_cooldown = 0
        self.transform_cooldown_max = 3.0  # 3 seconds
    
    def transform(self):
        if self.transform_cooldown <= 0:
            self.mode = "AIRCRAFT" if self.mode == "TANK" else "TANK"
            self.transform_cooldown = self.transform_cooldown_max
            # Create particle effect
            particle_system.create_transform_effect(self.x, self.y)
    
    def update(self, dt):
        if self.transform_cooldown > 0:
            self.transform_cooldown -= dt
```

9. **Difficulty Scaling**:
```python
def update_difficulty(score):
    difficulty_level = score // 200
    spawn_interval = max(0.5, 2.0 - (difficulty_level * 0.2))
    enemy_speed_multiplier = 1.0 + (difficulty_level * 0.1)
    return spawn_interval, enemy_speed_multiplier
```

10. **Screen Shake**:
```python
class Camera:
    def __init__(self):
        self.shake_time = 0
        self.shake_offset_x = 0
        self.shake_offset_y = 0
    
    def shake(self, duration=0.2):
        self.shake_time = duration
    
    def update(self, dt):
        if self.shake_time > 0:
            self.shake_time -= dt
            import random
            self.shake_offset_x = random.randint(-5, 5)
            self.shake_offset_y = random.randint(-5, 5)
        else:
            self.shake_offset_x = 0
            self.shake_offset_y = 0
    
    def apply(self, x, y):
        return x + self.shake_offset_x, y + self.shake_offset_y
```

11. **Performance Tips**:
```python
# Limit entities
MAX_PLAYER_BULLETS = 30
MAX_ENEMY_BULLETS = 50
MAX_ENEMIES = 20

# Use dirty rect updating (optional, for optimization)
# pygame.display.update(dirty_rects)

# Blit surfaces instead of drawing primitives repeatedly
# Cache rendered text
score_text = font.render(f"Score: {score}", True, WHITE)
```

### Stretch Goals (Optional)
- Boss enemy every 500 points with unique attack patterns
- Multiple weapon upgrade levels (triple shot, quad shot)
- Advanced particle effects (trails, sparks, debris)
- Sound effects and background music using pygame.mixer
- Persistent high score leaderboard (save to JSON file)
- Multiple difficulty levels (Easy, Normal, Hard) selectable from menu
- Achievements system (saved to file)
- Parallax scrolling background layers
- Screen transitions (fade in/out)
- Slow-motion effect on player death
- Power-up visual indicators showing active effects
- Replace geometric shapes with actual sprite images
- Gamepad/joystick support (pygame.joystick)
- Enemy formations and wave patterns
- Charge shot mechanic (hold space to charge)

### Testing
- Test all modes and transformations (smooth animation)
- Verify collision detection accuracy (bullets, enemies, player)
- Test at different window sizes (if resizable)
- Ensure smooth 60 FPS performance
- Test all power-ups work correctly
- Verify game doesn't crash on rapid input
- Test pause/resume functionality
- Test game over and restart
- Ensure proper cleanup (no memory leaks from particle lists)
- Test edge cases (many bullets on screen, screen boundaries)
- Verify audio doesn't cause lag (if implemented)
- Test on different systems (macOS, Linux, Windows)

## Success Criteria
- Game runs smoothly at 60 FPS on modern hardware
- All controls responsive and intuitive
- Transformation mechanic works correctly with visual feedback
- Collision detection is accurate (using pygame.Rect)
- Game is challenging but fair
- Visually clear and appealing (even with simple shapes)
- Smooth animations using delta time
- Clean code architecture with separated concerns
- Well-commented code
- Fun to play!

## Getting Started
1. Install Python 3.9+ and Pygame
2. Create project directory structure
3. Implement main.py with basic Pygame window and game loop
4. Create constants.py with all colors and game constants
5. Implement Player class with movement (start with simple rectangle)
6. Add shooting mechanics for both modes
7. Create Enemy classes with different movement patterns
8. Implement collision detection
9. Add transformation mechanic with cooldown
10. Create particle system for visual effects
11. Add UI (score, shields, mode indicator)
12. Polish with animations, screen shake, and difficulty scaling
13. Test and refine gameplay balance

## Code Structure Example

### Main Entry Point (main.py)
```python
import pygame
import sys
from game import Game

def main():
    pygame.init()
    game = Game()
    game.run()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
```

### Game Class Skeleton (game.py)
```python
import pygame
from player import Player
from enemy import GroundEnemy, AirEnemy, MixedEnemy
from particle import ParticleSystem
from constants import *

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Xenon")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Game objects
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100)
        self.enemies = []
        self.player_bullets = []
        self.enemy_bullets = []
        self.powerups = []
        self.particles = ParticleSystem()
        
        # Game state
        self.score = 0
        self.game_over = False
        
        # Timers
        self.enemy_spawn_timer = 0
        self.powerup_spawn_timer = 0
    
    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000.0
            self.handle_events()
            if not self.game_over:
                self.update(dt)
            self.render()
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_t:
                    self.player.transform()
    
    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.player.update(dt, keys)
        
        # Update all entities
        for enemy in self.enemies[:]:
            enemy.update(dt)
            if enemy.y > SCREEN_HEIGHT:
                self.enemies.remove(enemy)
        
        # Spawn enemies
        self.enemy_spawn_timer += dt
        if self.enemy_spawn_timer > 2.0:
            self.spawn_enemy()
            self.enemy_spawn_timer = 0
        
        # Collision detection
        self.check_collisions()
    
    def render(self):
        self.screen.fill(BACKGROUND)
        
        # Draw everything
        self.player.draw(self.screen)
        for enemy in self.enemies:
            enemy.draw(self.screen)
        for bullet in self.player_bullets:
            bullet.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
        
        pygame.display.flip()
    
    def draw_ui(self):
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score:05d}", True, UI_TEXT)
        self.screen.blit(score_text, (10, 10))
```

### Player Class Skeleton (player.py)
```python
import pygame
from constants import *

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.mode = "TANK"
        self.speed = 200  # pixels per second
        self.shields = 3
        self.invulnerable_time = 0
        self.transform_cooldown = 0
        self.shoot_cooldown = 0
        
    def update(self, dt, keys):
        # Movement
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed * dt
            
        # Clamp to screen
        self.x = max(20, min(SCREEN_WIDTH - 20, self.x))
        
        # Update cooldowns
        if self.transform_cooldown > 0:
            self.transform_cooldown -= dt
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt
        if self.invulnerable_time > 0:
            self.invulnerable_time -= dt
    
    def transform(self):
        if self.transform_cooldown <= 0:
            self.mode = "AIRCRAFT" if self.mode == "TANK" else "TANK"
            self.transform_cooldown = 3.0
            self.speed = 350 if self.mode == "AIRCRAFT" else 200
    
    def shoot(self):
        if self.shoot_cooldown <= 0:
            # Create bullet based on mode
            if self.mode == "TANK":
                self.shoot_cooldown = 0.2
                # Return single bullet
            else:
                self.shoot_cooldown = 0.125
                # Return three bullets (spread)
    
    def draw(self, screen):
        if self.mode == "TANK":
            # Draw tank
            pygame.draw.rect(screen, PLAYER_TANK, 
                           (self.x - 20, self.y - 15, 40, 30))
            pygame.draw.rect(screen, (50, 50, 50),
                           (self.x - 3, self.y - 25, 6, 15))
        else:
            # Draw aircraft
            points = [(self.x, self.y - 15),
                     (self.x - 20, self.y + 15),
                     (self.x + 20, self.y + 15)]
            pygame.draw.polygon(screen, PLAYER_AIRCRAFT, points)
```

### Constants File (constants.py)
```python
# Screen
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors (R, G, B)
BACKGROUND = (10, 14, 26)
PLAYER_TANK = (139, 115, 85)
PLAYER_AIRCRAFT = (192, 192, 192)
ENEMY_GROUND = (139, 0, 0)
ENEMY_AIR = (0, 255, 255)
ENEMY_MIXED = (255, 165, 0)
BULLET_PLAYER = (0, 191, 255)
BULLET_ENEMY = (255, 69, 0)
UI_TEXT = (255, 255, 255)

# Speeds (pixels per second)
PLAYER_TANK_SPEED = 200
PLAYER_AIRCRAFT_SPEED = 350
ENEMY_GROUND_SPEED = 100
ENEMY_AIR_SPEED = 150
ENEMY_MIXED_SPEED = 125

# Game constants
MAX_SHIELDS = 5
TRANSFORM_COOLDOWN = 3.0
```

Start with basic functionality and iterate, adding features incrementally!
