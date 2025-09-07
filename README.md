# Simple Pygame Game‑of‑Life

A tiny, self‑contained implementation of Conway’s **Game of Life** written in Python using **Pygame**.

Written as an exercice to code in python (that i don't know well) using vscode + continue extension linked to local ollama + gpt-oss:20b unning on my rtx 3090.

Xavier Hosxe - September 2025


---

## Overview

* Renders a grid of square cells (default 40 × 40).
* Lets you **draw** alive/dead cells by dragging the left mouse button.
* Offers basic controls for clearing, randomising and stepping through the animation.

<img src="images/gameoflife1.png" width="75%" alt="Game of Life Screenshot">

---

## Features

| Interaction | Action |
|-------------|--------|
| **Left click + drag** | Start drawing. The first cell determines whether you’ll be setting cells to *alive* (if the clicked cell was dead) or *dead* (if it was alive). Dragging continues to paint the same value.
| **Middle click** | Clears the entire grid.
| **Right click** | Toggles the simulation: press to start, release to pause.
| **Button 6** (wheel click or platform‑specific) | Randomises the grid.
| **Window resize** | Re‑creates the surface and redraws the grid automatically.

During simulation the grid updates at 6 FPS, otherwise you can freely paint at 60 FPS.

---

## How to run

```bash
# 1. Install dependencies
pip install pygame

# 2. Run the game
python src/main.py
```

> **Tip:** The script sets the window title to “Simple game of life” and starts a 1000 × 1000 window. You can change the size in `Game.__init__`.

---

## Project structure

```
src/
├── main.py     ← entry point & game logic
└── cells.py    ← (not shown) implements CellGrid and its helpers
README.md      ← this file
```

The `CellGrid` class (imported from `cells.py`) is responsible for:

* Holding the board state (`0` = dead, `1` = alive)
* Drawing the grid onto a Pygame surface
* Handling cell selection, clearing, randomisation, and pattern stepping

---

## Extending the code

* **Change grid size** – pass a different `GRID_SIZE` to `CellGrid()` or modify the default in `cells.py`.
* **Add UI elements** – the `Game` class can be expanded with buttons or a sidebar.
* **Speed control** – tweak the `clock_fps` values in `run()`.

---

## License

This small demo is released under the MIT License – feel free to adapt it as you wish.
