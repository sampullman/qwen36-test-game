# Qwen 3.6 Test Game

This is a test game written with OpenCode using qwen3.6-35b-a3b-q5 running locally.

A minimal PyGame arcade game — dodge falling enemies for as long as you can.

## Requirements

- Python 3.8+
- PyGame

## Installation

```bash
pip install pygame
```

## Run

```bash
python main.py
```

## Controls

| Key            | Action          |
|----------------|-----------------|
| Arrow keys / WASD | Move player |
| R / Space      | Restart (on Game Over) |
| Close window   | Quit            |

## How it works

- A green player square sits near the bottom of the screen.
- Red enemy squares fall from the top at random sizes and speeds.
- Your score increases as you survive and destroy enemies that pass off-screen.
- If any enemy collides with you, the game ends. Press **R** or **Space** to try again.
