# Dungeon Escape — Terminal Game in Docker

A simple interactive terminal dungeon game built with Python using `rich` and `readchar`, fully containerized with Docker.  
No GUI, no graphics, no X11 — just pure terminal gameplay.

## Gameplay

- Move with: W A S D  
- Avoid traps 💀  
- Collect treasure 💰  
- Find the exit 🚪  
- Quit anytime with Q  

## Run with Docker

### Build the image

```bash
docker build -t dungeon-game .
```
### Run the game

```bash
docker run -it --rm dungeon-game
```

### Project structure

```bash
.
├── Dockerfile
├── dungeon_game.py
└── README.md
```

### Tech Stack
- Python 3.10 (Conda)
- rich (terminal rendering)
- readchar (real-time keyboard input)
- Docker

### Requirements
- Docker installed
- Terminal that supports Unicode characters

### Why Docker?

- No Python installation needed
- No dependency conflicts
- Runs the same everywhere
- Perfect for demos and workshops

Enjoy escaping the dungeon 😎