# MIT License
# © 2025 Xavier Hosxe
# Permission is granted to use, copy, modify, and distribute this software.
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND.

# ------------------------------------------------------------------------------
# A very small Pygame wrapper that moves the main loop into a class
# Written after seeing EGO youtube video about game of life.
# ------------------------------------------------------------------------------
#
# The `Game` class is the core of this project.  It sets up a Pygame window,
# creates a `CellGrid` (the Game‑of‑Life board) and drives the event loop.
#
# Key interaction rules:
#   • Left mouse button (button 1) – Start drawing.  The first cell clicked
#     determines the paint value (alive or dead).  While the button is held
#     down, moving the mouse will draw every cell you pass over with that
#     same value.
#   • Middle mouse button (button 2) – Clear the cell grid.
#   • Right mouse button (button 3) – Start/stop the simulation.  Pressing
#     starts the automaton, releasing stops it.
#   • button 6 – Randomise the grid.
#   • Resizing the window recreates the surface and redraws the grid.
# ------------------------------------------------------------------------------

import pygame
from cells import CellGrid

class Game:
    """Encapsulates the Pygame window, the cell grid, and the event loop."""

    def __init__(self, window_size=(1010, 1010)):
        pygame.init()
        pygame.display.set_caption("Simple game of life")

        # Pygame primitives
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode(window_size, pygame.RESIZABLE)

        # Game objects
        self.grid = CellGrid()          # default GRID_SIZE = 40
        self.grid.drawCells(self.screen)

        # State flags
        self.running = True
        self.living = False
        self.drawing = False
        self.painting_value = 1

    # -----------------------------------------------------------------
    # Utility helpers – kept identical to the original logic
    # -----------------------------------------------------------------
    def _handle_resize(self, event):
        """Re‑create the surface with the new size and redraw."""
        self.grid.drawCells(self.screen)

    def _handle_mouse_down(self, event):
        if event.button == 1:          # left click → start drawing
            self.drawing = True
            under_mouse = self.grid.getCellUnderMouse(self.screen)
            self.painting_value = 1 if under_mouse == 0 else 0
        elif event.button == 2:        # middle click → clear
            self.grid.clearCells()
            self.grid.drawCells(self.screen)
        elif event.button == 3:        # right click → start simulation
            self.living = True
        elif event.button == 6:        # wheel click (or some platform) → randomize
            self.grid.randomCells()
            self.grid.drawCells(self.screen)

    def _handle_mouse_up(self, event):
        if event.button == 1:          # left mouse release
            self.drawing = False
        elif event.button == 3:        # right mouse release
            self.living = False

    # -----------------------------------------------------------------
    # Main loop
    # -----------------------------------------------------------------
    def run(self):
        """Main game loop – keep calling this from `__main__`."""
        while self.running:
            clock_fps = 60

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                elif event.type == pygame.VIDEORESIZE:
                    self._handle_resize(event)

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self._handle_mouse_down(event)

                elif event.type == pygame.MOUSEBUTTONUP:
                    self._handle_mouse_up(event)

            # Drawing or simulation
            if self.drawing:
                self.grid.fillCell(self.screen, self.painting_value)

            if self.living:
                self.grid.nextPattern()
                self.grid.drawCells(self.screen)
                clock_fps = 6          # slower refresh during simulation

            # Update display
            pygame.display.flip()
            self.clock.tick(clock_fps)

        pygame.quit()


# ------------------------------------------------------------------
# Run the game when this file is executed directly
# ------------------------------------------------------------------
if __name__ == "__main__":
    Game().run()