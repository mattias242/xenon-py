# Xenon - Python/Pygame Vertical Shooter

A modern recreation of the classic Amiga game Xenon, built with Python and Pygame. Features a scrolling map, dual-mode transforming ship, and intense vertical shooter action.

![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)
![Pygame Version](https://img.shields.io/badge/pygame-2.5+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

- **Dual-Mode Ship**: Transform between Tank (slow, powerful) and Aircraft (fast, spread shots)
- **Scrolling Map**: 5000-pixel vertical scrolling world with procedurally generated terrain
- **Three Enemy Types**: Ground, Air, and Mixed enemies with unique movement patterns
- **Particle Effects**: Explosions, smoke trails, damage effects
- **Progressive Difficulty**: Speed increases as you travel further
- **High Score System**: Persistent top 10 scores saved locally
- **Death Animation**: Epic 5-second explosion sequence

## Controls

| Key | Action |
|-----|--------|
| `←/→` or `A/D` | Move horizontally |
| `↑` or `W` | Scroll faster (boost forward) |
| `SPACE` | Shoot |
| `T` | Transform (Tank ↔ Aircraft) |
| `M` | Return to menu (from game over) |

## Game Mechanics

### Ship Modes

**Tank Mode** (Brown vehicle)
- Slower movement (200 px/sec)
- Single powerful blue laser
- Destroys ground enemies (red rectangles)

**Aircraft Mode** (Silver triangle)
- Faster movement (350 px/sec)
- Three-way spread shot
- Destroys air enemies (cyan circles)

**Mixed Enemies** (Yellow hexagons) can be destroyed by either mode.

### Scoring

- Ground Enemy: 10 points
- Air Enemy: 15 points
- Mixed Enemy: 12 points

## Installation

### Requirements

- Python 3.9 or higher
- Pygame 2.5 or higher

### Setup

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/xenon-py.git
cd xenon-py
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install pygame
```

4. Run the game:
```bash
python main.py
```

## Development

### Project Structure

```
xenon-py/
├── main.py          # Entry point
├── game.py          # Main game loop and state management
├── player.py        # Player ship logic
├── enemy.py         # Enemy classes
├── bullet.py        # Bullet classes
├── particle.py      # Particle effects
├── map.py           # Scrolling map system
├── constants.py     # Game constants
├── CLAUDE.md        # Detailed project specification
└── README.md        # This file
```

### Running Tests

```bash
# Syntax check
python -m py_compile *.py

# Run the game
python main.py
```

### Code Style

This project follows PEP 8 guidelines for Python code style.

## CI/CD

This project uses GitHub Actions for continuous integration with trunk-based development:

- **Automated Testing**: Runs on every push and pull request
- **Syntax Validation**: Python compilation check
- **Code Quality**: PEP 8 linting (optional)
- **Trunk-Based**: Direct commits to `main` branch with CI gates

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Roadmap

- [ ] Sound effects and background music
- [ ] Power-ups (speed, shields, weapons)
- [ ] Boss battles every 500 points
- [ ] Multiple weapon upgrade levels
- [ ] Gamepad/joystick support
- [ ] Advanced particle effects
- [ ] Sprite graphics (replace geometric shapes)

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Inspired by the classic Amiga game Xenon
- Built with [Pygame](https://www.pygame.org/)

## Author

Mattias Wahlberg

---

**Enjoy the game!** 🚀
