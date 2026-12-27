# Gravity Simulation
just a simple gravity simulation made in pygame
# Gravity Sandbox

A 2D gravity simulator made with Python and pygame. Throw planets around, watch them orbit, crash and merge.

## Features

- Every ball pulls on every other ball
- Collisions: slower hits merge, very fast hits bounce
- Ready-made scenes: Solar system, Binary stars and Swarm
- Custom presets with your own size and velocity
- Fading trails and velocity arrows
- Pause, aim and speed controls

## Run it

You need Python 3 and pygame-ce.

```bash
pip install pygame-ce
python gravity_sim.py
```

The window is 1980x1080.

## Controls

| Input | Action |
|---|---|
| Hold, drag, release (left mouse) | Make a ball and throw it |
| Space | Pause or resume |
| Drag a ball or arrow while paused | Change its velocity |
| N | New preset (size, x velocity, y velocity) |
| 1-9 | Use a preset |
| 0 | Back to free mode |
| Backspace | Remove the newest ball |
| C | Clear all |
| [ and ] | Slower or faster |
| H | Show or hide help |
| Esc | Main menu (cancels typing while making a preset) |

## How it works

Each step, every ball adds up the gravity from all the others:

```
F = G * m1 * m2 / r²
```

When two balls overlap, the force fades toward zero instead of blowing up. Each frame is split into 4 smaller steps so fast balls are less likely to pass through each other.

When balls merge, mass, momentum and volume are conserved.

## Limits

- Gravity is checked between every pair, so many balls will slow it down
- Balls don't spin or break into pieces
- Presets are lost when you close the game

## Ideas for later

- Particle-based planets that can break apart
- Barnes-Hut for more balls
- Saving presets

##Screenshots

![image alt](https://github.com/axmirt33-hash/Gravity-Simulation/blob/033524a7c1dd7d5658b8ffc989df100f6c4a8a41/screenshots/Screenshot%202026-12-27%20124920.png)
![image alt](https://github.com/axmirt33-hash/Gravity-Simulation/blob/033524a7c1dd7d5658b8ffc989df100f6c4a8a41/screenshots/Screenshot%202026-12-27%20132352.png)
![image alt](https://github.com/axmirt33-hash/Gravity-Simulation/blob/033524a7c1dd7d5658b8ffc989df100f6c4a8a41/screenshots/Screenshot%202026-12-27%20132454.png)
![image alt](https://github.com/axmirt33-hash/Gravity-Simulation/blob/033524a7c1dd7d5658b8ffc989df100f6c4a8a41/screenshots/Screenshot%202026-12-27%20132515.png)
![image alt](https://github.com/axmirt33-hash/Gravity-Simulation/blob/033524a7c1dd7d5658b8ffc989df100f6c4a8a41/screenshots/Screenshot%202026-12-27%20132751.png)
![image alt](https://github.com/axmirt33-hash/Gravity-Simulation/blob/033524a7c1dd7d5658b8ffc989df100f6c4a8a41/screenshots/Screenshot%202026-12-27%20132834.png)
![image alt](https://github.com/axmirt33-hash/Gravity-Simulation/blob/033524a7c1dd7d5658b8ffc989df100f6c4a8a41/screenshots/Screenshot%202026-12-27%20121235.png)

