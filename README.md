# Asteroids Clone

A fully functional, object-oriented clone of the classic arcade game *Asteroids*. This project was built from scratch as part of the backend engineering track on Boot.dev to master clean Python architecture, vector graphics pipelines, and frame-rate independent physics loops.

## 🚀 Core Features

- **Frame-Rate Independence (`dt`)**: Physics calculations, ship rotations, and movement use Delta Time to ensure identical gameplay speed across machines running at 30 FPS or 300 FPS.
- **Object-Oriented Design**: Leverages advanced Python inheritance patterns and Pygame Sprite Groups (`containers`) to automatically register, track, update, and render dynamic entities.
- **Polymorphic Collisions**: Implements circular hitboxes on top of complex polygon visualizations to efficiently resolve physical interactions.
- **Weapon Cooldown Timers**: Uses strict state variables to rate-limit spacebar projectile acceleration and projectile lifecycle loops.
- **Asteroid Splitting Vector Math**: Uses Python's `random` package alongside Pygame's `Vector2` mechanics to smoothly rotate velocity vectors, dynamically fracturing destroyed asteroids into multiple faster, smaller sub-entities.

## 🛠️ Built With

- **Language:** Python 3.13
- **Graphics Engine:** Pygame 2.6
- **Tooling/Environment Manager:** [Astral uv](https://github.com) (Blazing fast Python packaging)

## 📦 Getting Started

### Prerequisites
Make sure you have `uv` installed. If you don't have it, run:
```bash
curl -LsSf https://astral.sh | sh
```

### Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/akmoradi/bootdev-asteroids
   cd bootdev-asteroids
   ```
2. Run the project (it will automatically bootstrap Python 3.13 and all dependencies inside an isolated virtual environment):
   ```bash
   uv run main.py
   ```


