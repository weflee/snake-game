# Snake Game 🐍

A classic Snake game built with Python and Pygame.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green.svg)

## Features

- Smooth snake movement with gradient body coloring
- Animated food with pulsing effect
- Score tracking with high score persistence (per session)
- Pause / resume functionality
- Game over screen with restart option
- Clean, modern dark-themed UI
- Checkerboard grid background

## Requirements

- Python 3.8+
- Pygame 2.0+

## Installation

```bash
pip install pygame
```

## How to Play

```bash
python snake_game.py
```

### Controls

| Key | Action |
|---|---|
| Arrow Keys / WASD | Move the snake |
| P / ESC | Pause / Resume |
| R | Restart (after game over) |
| Q | Quit |

### Rules

1. Guide the snake to eat the red food
2. Each food eaten adds 10 points and grows the snake
3. Avoid hitting the walls or the snake's own body
4. Try to beat your high score!

## Project Structure

```
snake-game/
├── snake_game.py   # Main game file
├── README.md       # This file
└── requirements.txt
```

## License

MIT
